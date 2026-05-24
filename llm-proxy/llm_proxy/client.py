"""
LLM客户端
负责调用实际的LLM Provider API
"""

import json
import httpx
from typing import Dict, Any, AsyncGenerator
from loguru import logger

from llm_proxy.config import ProviderConfig, get_config
from llm_proxy.exceptions import LLMProxyError, TaskTimeoutError


class LLMClient:
    """LLM客户端基类"""

    def __init__(self, provider_config: ProviderConfig):
        self.config = provider_config
        global_config = get_config()
        self.effective_timeout = (
            provider_config.http_timeout_s or global_config.request_timeout_s
        )

    async def create_completion(self, request_data: Dict[str, Any]) -> Dict[str, Any]:
        """创建完成请求"""
        raise NotImplementedError

    async def create_completion_stream(
        self, request_data: Dict[str, Any]
    ) -> AsyncGenerator[Dict[str, Any], None]:
        """创建流式完成请求"""
        raise NotImplementedError

    async def close(self):
        """关闭客户端"""
        pass


class OpenAIClient(LLMClient):
    """OpenAI-compatible client"""

    def __init__(self, provider_config: ProviderConfig):
        super().__init__(provider_config)
        # 使用标准的OpenAI SDK
        try:
            from openai import AsyncOpenAI
            import httpx
            import os

            default_headers = None
            # OpenRouter 需要提供 Referer 与 X-Title 头部
            if provider_config.base_url and "openrouter.ai" in provider_config.base_url:
                default_headers = {
                    "HTTP-Referer": "http://localhost",
                    "X-Title": "LLM Proxy",
                }

            # 配置 httpx 代理（从环境变量读取）
            http_client_kwargs = {}
            http_proxy = os.environ.get("http_proxy") or os.environ.get("HTTP_PROXY")
            https_proxy = os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")
            
            if http_proxy or https_proxy:
                # 创建支持代理的 httpx 客户端
                proxies = {}
                if http_proxy:
                    proxies["http://"] = http_proxy
                if https_proxy:
                    proxies["https://"] = https_proxy
                
                http_client = httpx.AsyncClient(
                    proxies=proxies,
                    timeout=self.effective_timeout,
                    trust_env=True,  # 信任环境变量
                )
                http_client_kwargs["http_client"] = http_client
                logger.debug(f"OpenAI客户端使用代理配置 http_proxy={http_proxy} https_proxy={https_proxy}")

            # 创建AsyncOpenAI客户端，禁用SDK重试让上层处理
            self.client = AsyncOpenAI(
                api_key=provider_config.api_key,
                base_url=provider_config.base_url,
                timeout=self.effective_timeout,
                max_retries=0,  # 禁用SDK重试，让批量评测器处理重试
                default_headers=default_headers,
                **http_client_kwargs
            )

            # 保存配置信息
            self.api_key = provider_config.api_key
            self.base_url = provider_config.base_url.rstrip('/')
            self.default_headers = default_headers or {}
            
            logger.debug(f"OpenAI客户端初始化成功 base_url={provider_config.base_url}")
        except ImportError:
            logger.error("请安装openai包: pip install openai")
            raise


    async def _collect_stream_as_completion(self, req: Dict[str, Any]) -> Dict[str, Any]:
        """以 streaming 模式调用 API，收集所有 chunks 后重组为非 streaming 格式返回。
        用于规避 GLM Bedrock 后端对非流式请求 max_tokens > 16384 的限制。"""
        req = req.copy()
        req["stream"] = True
        content_parts, tool_calls_map = [], {}
        finish_reason = response_id = created = model_name = None
        role = "assistant"
        stream = await self.client.chat.completions.create(**req)
        async for chunk in stream:
            chunk_dict = chunk.model_dump()
            if response_id is None:
                response_id = chunk_dict.get("id")
                created = chunk_dict.get("created")
                model_name = chunk_dict.get("model")
            for choice in chunk_dict.get("choices", []):
                delta = choice.get("delta") or {}
                if delta.get("role"):
                    role = delta["role"]
                if delta.get("content"):
                    content_parts.append(delta["content"])
                for tc in delta.get("tool_calls") or []:
                    idx = tc.get("index", 0)
                    if idx not in tool_calls_map:
                        tool_calls_map[idx] = {"id": "", "type": "function", "function": {"name": "", "arguments": ""}}
                    if tc.get("id"):
                        tool_calls_map[idx]["id"] = tc["id"]
                    func = tc.get("function") or {}
                    if func.get("name"):
                        tool_calls_map[idx]["function"]["name"] += func["name"]
                    if func.get("arguments"):
                        tool_calls_map[idx]["function"]["arguments"] += func["arguments"]
                if choice.get("finish_reason"):
                    finish_reason = choice["finish_reason"]
        message = {"role": role, "content": "".join(content_parts) if content_parts else None}
        if tool_calls_map:
            message["tool_calls"] = [tool_calls_map[k] for k in sorted(tool_calls_map.keys())]
        return {
            "id": response_id or "unknown",
            "object": "chat.completion",
            "created": created or 0,
            "model": model_name or req.get("model", ""),
            "choices": [{"index": 0, "message": message, "finish_reason": finish_reason or "stop", "logprobs": None}],
            "usage": None,
        }

    async def create_completion(self, request_data: Dict[str, Any]) -> Dict[str, Any]:
        """创建OpenAI完成请求，带重试机制"""
        import asyncio
        max_retries = 3
        base_delay = 2
        last_error = None

        for attempt in range(max_retries):
            try:
                req = request_data.copy()

                # 移除 GLM API 不支持的字段
                for field in ["metadata", "betas"]:
                    req.pop(field, None)

                # 处理自定义参数：将 OpenAI SDK 不支持的参数移到 extra_body
                extra_body = req.get("extra_body", {})
                if "chat_template_kwargs" in req:
                    extra_body["chat_template_kwargs"] = req.pop("chat_template_kwargs")

                # 如果配置了供应商信息（OpenRouter），添加到请求中
                if self.config.provider:
                    extra_body["provider"] = self.config.provider
                    logger.debug(f"添加OpenRouter供应商配置: {self.config.provider}")

                # 只有在 extra_body 不为空时才添加
                if extra_body:
                    req["extra_body"] = extra_body

                # 检查是否需要 streaming 模式
                # 1. GLM Bedrock 后端限制：非流式请求 max_tokens <= 16384
                # 2. force_stream 配置强制使用 streaming（某些 API 要求流式请求）
                max_tok = req.get("max_tokens") or req.get("max_completion_tokens") or 0
                if max_tok > 16384 or get_config().force_stream:
                    logger.debug(f"max_tokens={max_tok} force_stream={get_config().force_stream}，切换为 streaming 模式收集响应")
                    result = await self._collect_stream_as_completion(req)
                else:
                    req["stream"] = False
                    response = await self.client.chat.completions.create(**req)
                    result = response.model_dump()

                # 安全提取finish_reason
                finish_reason = None
                try:
                    choices = result.get("choices")
                    if isinstance(choices, list) and choices:
                        first_choice = choices[0]
                        if isinstance(first_choice, dict):
                            finish_reason = first_choice.get("finish_reason")
                        else:
                            finish_reason = getattr(first_choice, "finish_reason", None)
                except Exception:
                    finish_reason = None

                logger.debug(f"OpenAI API调用成功 model={req.get('model')} finish_reason={finish_reason}")
                return result

            except Exception as e:
                last_error = e
                error_str = str(e).lower()
                is_retryable = any(x in error_str for x in ["timeout", "i/o", "connection", "network", "badrequest"])

                if is_retryable and attempt < max_retries - 1:
                    delay = base_delay * (2 ** attempt)
                    logger.warning(f"OpenAI API调用失败 (尝试 {attempt + 1}/{max_retries}): {e}, {delay}秒后重试...")
                    await asyncio.sleep(delay)
                    continue
                break

        # 所有重试都失败，处理最后的错误
        e = last_error
        # 加强错误细节，内联到日志文本
        # 注意：某些 OpenAI SDK 异常的 __str__ 会在非标准响应格式下抛出 KeyError，需要安全转换
        try:
            err_str = str(e)
        except Exception:
            err_str = repr(e)
        extra: Dict[str, Any] = {
            "error": err_str,
            "error_type": type(e).__name__,
            "model": request_data.get("model"),
        }
        try:
            import openai  # type: ignore

            if isinstance(e, openai.APIError) or isinstance(
                e, getattr(openai, "APIStatusError", tuple())
            ):
                for attr in (
                    "status_code",
                    "request_id",
                    "code",
                    "type",
                    "message",
                ):
                    if hasattr(e, attr):
                        extra[attr] = getattr(e, attr)
                resp = getattr(e, "response", None)
                if resp is not None:
                    try:
                        extra["provider_status_code"] = getattr(
                            resp, "status_code", None
                        )
                        try:
                            body_json = resp.json()
                            import json as _json

                            extra["provider_body_json"] = _json.dumps(
                                body_json, ensure_ascii=False
                            )[:2000]
                        except Exception:
                            try:
                                body_text = (
                                    resp.text if hasattr(resp, "text") else None
                                )
                                if body_text is None and hasattr(resp, "content"):
                                    body_text = (
                                        resp.content.decode(
                                            "utf-8", errors="ignore"
                                        )
                                        if isinstance(resp.content, bytes)
                                        else str(resp.content)
                                    )
                                if body_text:
                                    extra["provider_body_text"] = body_text[:2000]
                            except Exception as body_e:
                                extra["body_extraction_error"] = str(body_e)
                    except Exception as resp_e:
                        extra["response_processing_error"] = str(resp_e)
        except Exception:
            pass
        # 使用字符串拼接避免 Loguru 格式化问题
        logger.error("OpenAI API调用失败: " + str(extra))

        # 检查是否是超时错误
        if "timeout" in str(e).lower() or "timed out" in str(e).lower():
            raise TaskTimeoutError(
                message=f"LLM API调用超时: {str(e)}",
                timeout_seconds=self.effective_timeout,
                **extra
            )

        # 抛出LLM代理错误
        # 从extra中移除会与LLMProxyError参数冲突的键
        conflicting_keys = {"model", "message", "provider", "status_code", "code", "type"}
        extra_without_conflicts = {k: v for k, v in extra.items() if k not in conflicting_keys}
        raise LLMProxyError(
            message=f"OpenAI API调用失败: {str(e)}",
            provider="openai",
            model=request_data.get("model"),
            status_code=extra.get("status_code"),
            **extra_without_conflicts
        )

    async def create_completion_stream(
        self, request_data: Dict[str, Any]
    ) -> AsyncGenerator[Dict[str, Any], None]:
        """创建OpenAI流式完成请求"""
        request_data = request_data.copy()
        request_data["stream"] = True

        # 移除 GLM API 不支持的字段
        for field in ["metadata", "betas"]:
            request_data.pop(field, None)

        # 处理自定义参数：将 OpenAI SDK 不支持的参数移到 extra_body
        extra_body = request_data.get("extra_body", {})
        
        # chat_template_kwargs 是后端自定义参数，需要放到 extra_body
        if "chat_template_kwargs" in request_data:
            extra_body["chat_template_kwargs"] = request_data.pop("chat_template_kwargs")
        
        # 如果配置了供应商信息（OpenRouter），添加到请求中
        if self.config.provider:
            extra_body["provider"] = self.config.provider
            logger.debug(f"添加OpenRouter供应商配置到流式请求: {self.config.provider}")
        
        # 只有在 extra_body 不为空时才添加
        if extra_body:
            request_data["extra_body"] = extra_body

        try:
            # 使用OpenAI SDK流式API调用
            stream = await self.client.chat.completions.create(**request_data)
            async for chunk in stream:
                # 将OpenAI的流式chunk转换为字典格式
                chunk_dict = chunk.model_dump()
                yield chunk_dict
        except Exception as e:
            try:
                err_str = str(e)
            except Exception:
                err_str = repr(e)
            extra: Dict[str, Any] = {
                "error": err_str,
                "error_type": type(e).__name__,
                "model": request_data.get("model"),
            }
            try:
                import openai  # type: ignore

                if isinstance(e, openai.APIError) or isinstance(
                    e, getattr(openai, "APIStatusError", tuple())
                ):
                    # 常见可用字段：status_code, request_id, code, type, message, response
                    for attr in (
                        "status_code",
                        "request_id",
                        "code",
                        "type",
                        "message",
                    ):
                        if hasattr(e, attr):
                            extra[attr] = getattr(e, attr)
                    # 尝试获取响应体
                    resp = getattr(e, "response", None)
                    if resp is not None:
                        try:
                            extra["provider_status_code"] = getattr(
                                resp, "status_code", None
                            )
                            # httpx.Response.text/json 兼容
                            body_text = None
                            try:
                                body_json = resp.json()
                                import json as _json

                                extra["provider_body_json"] = _json.dumps(
                                    body_json, ensure_ascii=False
                                )[:2000]
                            except Exception:
                                body_text = getattr(resp, "text", None)
                                if body_text is None and hasattr(resp, "content"):
                                    body_text = resp.content.decode(
                                        "utf-8", errors="ignore"
                                    )
                                if body_text:
                                    # 限制长度，避免日志过大
                                    extra["provider_body_text"] = body_text[:2000]
                        except Exception:
                            pass
            except Exception:
                # openai包属性访问可能失败，忽略
                pass
            
            logger.error("OpenAI流式API调用异常: " + str(extra))
            raise RuntimeError(f"OpenAI create_completion_stream error: {str(extra)}")

    async def close(self):
        """关闭OpenAI客户端"""
        # 关闭异步客户端
        if hasattr(self, "client"):
            await self.client.close()


class AnthropicClient(LLMClient):
    """Anthropic客户端"""

    def __init__(self, provider_config: ProviderConfig):
        super().__init__(provider_config)
        # 初始化httpx客户端，解决SSL兼容性问题
        # 使用与OpenAI客户端相同的SSL配置
        import ssl
        import os
        
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        ssl_context.minimum_version = ssl.TLSVersion.TLSv1
        ssl_context.maximum_version = ssl.TLSVersion.TLSv1_3

        # 配置代理（从环境变量读取）
        # httpx 0.26+ 使用 proxy 参数（字符串）而不是 proxies（字典）
        proxy_url = None
        https_proxy = os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")
        http_proxy = os.environ.get("http_proxy") or os.environ.get("HTTP_PROXY")
        
        # 优先使用 https_proxy，因为我们访问的是 HTTPS API
        if https_proxy:
            proxy_url = https_proxy
        elif http_proxy:
            proxy_url = http_proxy
        
        if proxy_url:
            logger.debug(f"Anthropic客户端使用代理配置 proxy_url={proxy_url}")

        # 创建客户端参数
        client_kwargs = {
            "base_url": (provider_config.base_url or "https://api.anthropic.com").rstrip('/'),
            "headers": self._get_default_headers(),
            "timeout": self.effective_timeout,
            "verify": ssl_context,  # 使用自定义SSL上下文
            "follow_redirects": True,
            "limits": httpx.Limits(max_keepalive_connections=10, max_connections=20),
            "trust_env": True,  # 信任环境变量
        }
        
        # 如果有代理，添加 proxy 参数
        if proxy_url:
            client_kwargs["proxy"] = proxy_url
        
        self.client = httpx.AsyncClient(**client_kwargs)
        
        logger.debug(f"Anthropic客户端初始化成功 base_url={self.client.base_url} has_proxy={bool(proxy_url)}")

    def _get_default_headers(self) -> Dict[str, str]:
        """构建默认headers，支持不同provider的认证格式"""
        # MiniMax使用JWT token，直接放在Authorization中，不需要Bearer前缀
        # 通过base_url判断是否是MiniMax API
        is_minimax = self.config.base_url and "minimaxi.com" in self.config.base_url
        
        if is_minimax:
            # MiniMax API的认证格式
            # 尝试使用 Bearer 前缀（标准 OAuth2 格式）
            headers = {
                "Authorization": f"Bearer {self.config.api_key}",
                "Content-Type": "application/json",
                "anthropic-version": "2023-06-01",
            }
            return headers
        else:
            # Anthropic标准格式
            headers = {
                "x-api-key": self.config.api_key,
                "Content-Type": "application/json",
                "anthropic-version": "2023-06-01",
            }
            return headers

    async def create_completion(self, request_data: Dict[str, Any]) -> Dict[str, Any]:
        """创建Anthropic完成请求"""
        try:
            response = await self.client.post("v1/messages", json=request_data)
            response.raise_for_status()

            result = response.json()
            logger.debug(f"Anthropic API调用成功 model={request_data.get('model')} stop_reason={result.get('stop_reason')}")

            return result

        except httpx.HTTPStatusError as e:
            # 安全地获取错误响应内容
            try:
                error_text = e.response.text
            except Exception:
                # 如果无法读取文本内容，使用状态码作为错误信息
                error_text = f"HTTP {e.response.status_code}"
            logger.error(
                "Anthropic API调用失败",
                status_code=e.response.status_code,
                error=error_text,
                model=request_data.get("model"),
            )
            raise
        except Exception as e:
            logger.error(
                f"Anthropic API调用异常 model={request_data.get('model')} error={str(e)}",
                exc_info=True
            )
            raise

    async def create_completion_stream(
        self, request_data: Dict[str, Any]
    ) -> AsyncGenerator[Dict[str, Any], None]:
        """创建Anthropic流式完成请求"""
        request_data = request_data.copy()
        request_data["stream"] = True

        try:
            async with self.client.stream(
                "POST", "v1/messages", json=request_data
            ) as response:
                response.raise_for_status()

                async for line in response.aiter_lines():
                    if line.strip():
                        if line.startswith("data: "):
                            chunk_data = line[6:]

                            try:
                                chunk = json.loads(chunk_data)
                                yield chunk
                            except json.JSONDecodeError as e:
                                logger.debug(f"解析Anthropic流式响应失败 chunk={chunk_data[:100]}")
                                continue

        except httpx.HTTPStatusError as e:
            # 对于流式响应，不能直接访问.text，需要先读取内容
            try:
                error_text = e.response.text
            except Exception:
                # 如果无法读取文本内容，使用状态码作为错误信息
                error_text = f"HTTP {e.response.status_code}"
            logger.error(
                f"Anthropic流式API调用失败 model={request_data.get('model')} status_code={e.response.status_code}",
                exc_info=True
            )
            raise
        except Exception as e:
            logger.error(
                f"Anthropic流式API调用异常 model={request_data.get('model')} error={str(e)}",
                exc_info=True
            )
            raise

    async def close(self):
        """关闭Anthropic客户端"""
        if hasattr(self, "client"):
            await self.client.aclose()


class ClientManager:
    """客户端管理器"""

    def __init__(self):
        self.clients: Dict[str, LLMClient] = {}

    def get_client(self, provider_config: ProviderConfig) -> LLMClient:
        """获取或创建客户端"""
        if provider_config.name not in self.clients:
            # 优先根据type判断，再根据name判断
            if provider_config.type == "openai" or provider_config.name == "openai":
                self.clients[provider_config.name] = OpenAIClient(provider_config)
            elif provider_config.type == "anthropic" or provider_config.name == "anthropic":
                self.clients[provider_config.name] = AnthropicClient(provider_config)
            elif provider_config.name == "azure":
                # Azure使用OpenAI客户端
                self.clients[provider_config.name] = OpenAIClient(provider_config)
            else:
                raise ValueError(f"不支持的Provider: {provider_config.name} (type: {provider_config.type})")

        return self.clients[provider_config.name]

    async def close_all(self):
        """关闭所有客户端"""
        for client in self.clients.values():
            await client.close()
        self.clients.clear()


# 全局客户端管理器
client_manager = ClientManager()
