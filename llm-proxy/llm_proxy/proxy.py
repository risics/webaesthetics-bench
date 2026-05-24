"""
LLM代理服务核心实现
支持多种Agent框架格式与LLM Provider格式之间的转换
"""

import asyncio
import hashlib
import json
import uuid
import time
from typing import Dict, Any, Optional, AsyncGenerator
from datetime import datetime
from loguru import logger

from llm_proxy.converters.openai import OpenAIConverter
from llm_proxy.converters.anthropic import AnthropicConverter
from llm_proxy.tracer import SessionTracer
from llm_proxy.config import get_config
from llm_proxy.client import client_manager
from llm_proxy.exceptions import (
    InvalidRequestError,
)


class LLMProxy:
    """LLM代理服务主类"""

    def __init__(self, trace_root: Optional[str] = None):
        # 支持的格式列表（不再共享converter实例，每个请求创建独立实例）
        self.supported_formats = ["openai", "anthropic"]

        # 初始化轨迹记录器
        self.tracer = SessionTracer(base_dir=trace_root or "./logs")

        # 非流式请求去重缓存：相同消息的并发请求共享同一个 in-flight Future
        # key: MD5(model + messages), value: asyncio.Future[provider_response]
        self._pending_completions: Dict[str, asyncio.Future] = {}

    def _compute_dedup_key(self, provider_request: Dict[str, Any]) -> str:
        """计算请求去重键（基于 model + messages）"""
        key_data = {
            "model": provider_request.get("model", ""),
            "messages": provider_request.get("messages", []),
        }
        serialized = json.dumps(key_data, sort_keys=True, ensure_ascii=False)
        return hashlib.md5(serialized.encode()).hexdigest()
    
    def _create_converter(self, format_name: str):
        """为每个请求创建独立的converter实例，避免并发请求状态混乱"""
        if format_name == "openai":
            return OpenAIConverter()
        elif format_name == "anthropic":
            return AnthropicConverter()
        else:
            raise InvalidRequestError(
                message=f"不支持的格式: {format_name}",
                request_type="llm_proxy",
                supported_formats=self.supported_formats
            )

    async def proxy_request(
        self,
        agent_format: str,
        provider_format: str,
        request_data: Dict[str, Any],
        task_id: Optional[str] = None,
        trace_id: Optional[str] = None,
        workspace_dir: Optional[str] = None,
        agent_framework: Optional[str] = None,
        agent_version: Optional[str] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> Dict[str, Any]:
        """
        代理LLM请求

        Args:
            agent_format: Agent框架格式 (claude_code, openai等)
            provider_format: LLM Provider格式 (openai, anthropic等)
            request_data: 请求数据
            task_id: 任务ID
            trace_id: 轨迹ID
            workspace_dir: 工作目录
            agent_framework: Agent框架名称
            agent_version: Agent框架版本
            headers: HTTP请求头

        Returns:
            转换后的响应数据
        """
        request_id = str(uuid.uuid4())
        start_time = time.time()

        provider_request: Optional[Dict[str, Any]] = None
        try:
            # 1. 验证格式支持
            if agent_format not in self.supported_formats:
                raise InvalidRequestError(
                    message=f"不支持的Agent格式: {agent_format}",
                    request_type="llm_proxy",
                    agent_format=agent_format,
                    supported_formats=self.supported_formats
                )
            if provider_format not in self.supported_formats:
                raise InvalidRequestError(
                    message=f"不支持的Provider格式: {provider_format}",
                    request_type="llm_proxy",
                    provider_format=provider_format,
                    supported_formats=self.supported_formats
                )

            # 为每个请求创建独立的converter实例
            agent_converter = self._create_converter(agent_format)
            provider_converter = self._create_converter(provider_format)

            logger.debug(f"开始处理LLM请求 request_id={request_id} agent_format={agent_format} provider_format={provider_format}")

            # 1.5. 记录原始Agent请求（proxy处理之前）
            await self.tracer.record_agent_request(
                request_id=request_id,
                task_id=task_id,
                trace_id=trace_id,
                agent_format=agent_format,
                raw_request=request_data,
                timestamp=datetime.utcnow(),
                workspace_dir=workspace_dir,
                agent_framework=agent_framework,
                agent_version=agent_version,
                headers=headers,
            )

            # 2. Agent格式 -> 标准格式
            standard_request = agent_converter.from_agent_format(request_data)

            # 3. 标准格式 -> Provider格式
            provider_request = provider_converter.to_provider_format(standard_request)

            # 4. 应用模型映射（使用统一的 ModelMapper）
            if "model" in provider_request:
                original_model = provider_request["model"]
                mapped_model = get_config().get_model_mapping(original_model)
                if mapped_model != original_model:
                    provider_request["model"] = mapped_model
                    logger.debug(f"应用模型映射: {original_model} -> {mapped_model}")

            # 5. 记录映射后的Provider请求
            await self.tracer.record_proxy_provider_request(
                request_id=request_id,
                task_id=task_id,
                trace_id=trace_id,
                provider_format=provider_format,
                raw_request=provider_request,
                timestamp=datetime.utcnow(),
                workspace_dir=workspace_dir,
            )

            # 7. 调用实际的LLM Provider（带请求去重：相同消息的重试复用 in-flight 请求）
            dedup_key = self._compute_dedup_key(provider_request)
            existing_future = self._pending_completions.get(dedup_key)

            if existing_future is not None:
                # 相同消息的请求正在 in-flight，等待它完成（最多等 290 秒）
                logger.info(
                    f"[Dedup] 发现相同消息的 in-flight 请求，等待复用结果 key={dedup_key[:8]} request_id={request_id}"
                )
                try:
                    provider_response = await asyncio.wait_for(
                        asyncio.shield(existing_future), timeout=290.0
                    )
                    logger.info(
                        f"[Dedup] 复用成功 key={dedup_key[:8]} request_id={request_id}"
                    )
                except asyncio.TimeoutError:
                    logger.warning(
                        f"[Dedup] 等待 in-flight 请求超时 key={dedup_key[:8]} request_id={request_id}"
                    )
                    raise TimeoutError("In-flight GLM request timed out after 290s")
            else:
                # 无 in-flight 请求，发起新的 LLM 调用
                future: asyncio.Future = asyncio.get_running_loop().create_future()
                self._pending_completions[dedup_key] = future
                try:
                    provider_response = await self._call_llm_provider(
                        provider_format, provider_request, request_id
                    )
                    if not future.done():
                        future.set_result(provider_response)
                except Exception as e:
                    if not future.done():
                        future.set_exception(e)
                    raise
                finally:
                    self._pending_completions.pop(dedup_key, None)

            if provider_response is None:
                raise ValueError("Provider returned empty response")

            # 8. 记录原始Provider响应
            await self.tracer.record_proxy_provider_response(
                request_id=request_id,
                task_id=task_id,
                trace_id=trace_id,
                provider_format=provider_format,
                raw_response=provider_response,
                duration=time.time() - start_time,
                timestamp=datetime.utcnow(),
                workspace_dir=workspace_dir,
            )

            # 9. Provider格式 -> 标准格式
            standard_response = provider_converter.from_provider_format(
                provider_response
            )

            # 10. 标准格式 -> Agent格式
            agent_response = agent_converter.to_agent_format(standard_response)

            # 8.5. 记录最终Agent响应（proxy处理之后）
            await self.tracer.record_agent_response(
                request_id=request_id,
                task_id=task_id,
                trace_id=trace_id,
                agent_format=agent_format,
                raw_response=agent_response,
                duration=time.time() - start_time,
                timestamp=datetime.utcnow(),
                workspace_dir=workspace_dir,
                agent_framework=agent_framework,
                agent_version=agent_version,
            )

            duration = time.time() - start_time
            logger.debug(
                f"LLM请求处理完成 request_id={request_id} duration={duration:.2f}s "
                f"input_tokens={standard_response.get('usage', {}).get('input_tokens', 0)} "
                f"output_tokens={standard_response.get('usage', {}).get('output_tokens', 0)}"
            )

            return agent_response

        except Exception as e:
            duration = time.time() - start_time

            _safe_err = str(e).replace('{', '{{').replace('}', '}}')
            logger.opt(exception=True).error(
                f"LLM请求处理失败 request_id={request_id} agent_format={agent_format} "
                f"provider_format={provider_format} model={(provider_request or {}).get('model')} "
                f"error={_safe_err} error_type={type(e).__name__} duration={duration:.2f}s"
            )

            # 记录错误轨迹
            await self.tracer.record_llm_error(
                request_id=request_id,
                task_id=task_id,
                trace_id=trace_id,
                error=str(e),
                duration=duration,
                timestamp=datetime.utcnow(),
                context={
                    "agent_format": agent_format,
                    "provider_format": provider_format,
                    "provider_request": provider_request,
                },
            )

            raise

    async def proxy_streaming_request(
        self,
        agent_format: str,
        provider_format: str,
        request_data: Dict[str, Any],
        task_id: Optional[str] = None,
        trace_id: Optional[str] = None,
        workspace_dir: Optional[str] = None,
        agent_framework: Optional[str] = None,
        agent_version: Optional[str] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> AsyncGenerator[str, None]:
        """
        代理流式LLM请求

        Args:
            agent_format: Agent框架格式
            provider_format: LLM Provider格式
            request_data: 请求数据
            task_id: 任务ID
            trace_id: 轨迹ID
            workspace_dir: 工作目录
            agent_framework: Agent框架名称
            agent_version: Agent框架版本
            headers: HTTP请求头

        Yields:
            流式响应数据
        """
        request_id = str(uuid.uuid4())
        start_time = time.time()

        # 验证格式支持
        if agent_format not in self.supported_formats:
            raise InvalidRequestError(
                message=f"不支持的Agent格式: {agent_format}",
                request_type="llm_proxy_stream",
                agent_format=agent_format,
                supported_formats=self.supported_formats
            )
        if provider_format not in self.supported_formats:
            raise InvalidRequestError(
                message=f"不支持的Provider格式: {provider_format}",
                request_type="llm_proxy_stream",
                provider_format=provider_format,
                supported_formats=self.supported_formats
            )

        # 为每个请求创建独立的converter实例
        agent_converter = self._create_converter(agent_format)
        provider_converter = self._create_converter(provider_format)

        try:
            logger.debug(f"开始处理流式LLM请求 request_id={request_id} agent_format={agent_format} provider_format={provider_format}")

            # 记录原始Agent请求（proxy处理之前）
            await self.tracer.record_agent_request(
                request_id=request_id,
                task_id=task_id,
                trace_id=trace_id,
                agent_format=agent_format,
                raw_request=request_data,
                timestamp=datetime.utcnow(),
                workspace_dir=workspace_dir,
                agent_framework=agent_framework,
                agent_version=agent_version,
                headers=headers,
            )

            # Agent格式 -> 标准格式 -> Provider格式
            standard_request = agent_converter.from_agent_format(request_data)
            
            # OpenAI→OpenAI时直接使用
            if agent_format == provider_format == 'openai':
                provider_request = standard_request
            else:
                provider_request = provider_converter.to_provider_format(standard_request)

            # 应用模型映射（使用统一的 ModelMapper）
            if "model" in provider_request:
                original_model = provider_request["model"]
                mapped_model = get_config().get_model_mapping(original_model)
                if mapped_model != original_model:
                    provider_request["model"] = mapped_model
                    logger.debug(f"应用模型映射: {original_model} -> {mapped_model}")

            # 记录映射后的Provider请求
            await self.tracer.record_proxy_provider_request(
                request_id=request_id,
                task_id=task_id,
                trace_id=trace_id,
                provider_format=provider_format,
                raw_request=provider_request,
                timestamp=datetime.utcnow(),
                workspace_dir=workspace_dir,
            )

            # 转换流式响应 - 初始化累积的响应结构
            accumulated_response = {"content": "", "usage": {}}
            # 根据provider格式初始化响应结构
            if provider_format == "anthropic":
                # Anthropic格式初始化
                accumulated_provider_response = {
                    "content": [],
                    "usage": {},
                    "type": "message",
                    "role": "assistant",
                }
            else:
                # OpenAI格式初始化
                accumulated_provider_response = {
                    "content": "",  # 顶层的content用于累积所有文本内容
                    "reasoning_content": "",  # 顶层的reasoning_content用于累积推理内容
                    "usage": {},
                    "choices": [],
                    "type": "message",
                    "role": "assistant",
                }

            last_chunk = None
            # 累积实际返回给客户端的流式数据
            actual_stream_data = []
            try:
                provider_stream = self._call_llm_provider_stream(
                    provider_format, provider_request, request_id
                )

                # 使用 asyncio.wait 实现 keepalive：每30秒向 Claude Code 发送一次 ping，
                # 防止 GLM5.1 等慢速模型（生成时间超过5分钟）导致 Claude Code 超时断开
                _KEEPALIVE_INTERVAL = 30.0
                _aiter = provider_stream.__aiter__()
                _next_task = asyncio.ensure_future(_aiter.__anext__())

                while True:
                    done, _ = await asyncio.wait({_next_task}, timeout=_KEEPALIVE_INTERVAL)

                    if not done:
                        # 超时，发送 SSE ping 保持连接
                        if agent_format == "anthropic":
                            _ping_sse = 'event: ping\ndata: {"type": "ping"}\n\n'
                            yield _ping_sse
                        continue

                    # 获取结果（可能是 chunk 或异常）
                    try:
                        chunk = _next_task.result()
                    except StopAsyncIteration:
                        break  # 流正常结束

                    # 调度下一个 chunk
                    _next_task = asyncio.ensure_future(_aiter.__anext__())

                    last_chunk = chunk
                    # 累积原始Provider响应 - 支持不同的响应格式

                    # OpenAI格式的流式响应
                    if "choices" in chunk and chunk["choices"] and len(chunk["choices"]) > 0:
                        self._ensure_provider_response_structure(accumulated_provider_response)
                        
                        choice = chunk["choices"][0]
                        delta = choice.get("delta") or {}

                        # 处理文本内容
                        if "content" in delta:
                            content_text = delta["content"]
                            if content_text is not None:  # 检查content不为None
                                accumulated_provider_response["content"] += content_text
                                accumulated_provider_response["choices"][0]["message"][
                                    "content"
                                ] += content_text
                        
                        # 处理推理内容（GLM MaaS等支持thinking的接口）
                        if "reasoning_content" in delta:
                            reasoning_text = delta["reasoning_content"]
                            if reasoning_text is not None:  # 检查reasoning_content不为None
                                accumulated_provider_response["reasoning_content"] += reasoning_text
                        
                        # 处理工具调用
                        if "tool_calls" in delta and delta["tool_calls"] is not None:
                            # 确保结构完整
                            self._ensure_provider_response_structure(accumulated_provider_response)

                            for tool_call in delta["tool_calls"]:
                                index = tool_call.get("index", 0)
                                
                                # 验证索引有效性
                                if index < 0:
                                    logger.debug(f"工具调用索引无效 index={index}，跳过")
                                    continue

                                # 确保有足够的工具调用槽位
                                current_length = len(accumulated_provider_response["choices"][0]["message"]["tool_calls"])
                                if current_length <= index:
                                    logger.debug(f"扩展工具调用槽位 current_length={current_length} target_index={index}")
                                    while current_length <= index:
                                        accumulated_provider_response["choices"][0]["message"]["tool_calls"].append({
                                            "id": "",
                                            "type": "function",
                                            "function": {"name": "", "arguments": ""}
                                        })
                                        current_length += 1

                                # 累积工具调用信息
                                if index < len(accumulated_provider_response["choices"][0]["message"]["tool_calls"]):
                                    acc_tool_call = accumulated_provider_response["choices"][0]["message"]["tool_calls"][index]
                                else:
                                    logger.debug(f"工具调用索引超出范围 index={index} array_length={len(accumulated_provider_response['choices'][0]['message']['tool_calls'])}")
                                    continue

                                if tool_call.get("id") is not None:
                                    acc_tool_call["id"] = tool_call.get("id")
                                if tool_call.get("type"):
                                    acc_tool_call["type"] = tool_call["type"]

                                function = tool_call.get("function", {})
                                if function.get("name"):
                                    acc_tool_call["function"]["name"] = function["name"]
                                if "arguments" in function and function.get("arguments") is not None:
                                    # 累积参数碎片（字符串追加）
                                    acc_tool_call["function"]["arguments"] += function.get("arguments", "")
                        
                        # 处理结束原因
                        if "finish_reason" in choice:
                            # 确保结构完整
                            self._ensure_provider_response_structure(accumulated_provider_response)
                            accumulated_provider_response["choices"][0]["finish_reason"] = choice["finish_reason"]

                    # Anthropic格式的流式响应
                    elif "type" in chunk:
                        if chunk["type"] == "message_start" and "message" in chunk:
                            # 复制message的基本信息
                            for key in ["id", "type", "role", "model"]:
                                if key in chunk["message"]:
                                    accumulated_provider_response[key] = chunk[
                                        "message"
                                    ][key]
                        elif chunk["type"] == "content_block_start":
                            # 新的内容块开始
                            index = chunk.get("index", 0)
                            content_block = chunk.get("content_block", {})
                            # 确保content数组有足够的位置
                            while (
                                len(accumulated_provider_response["content"]) <= index
                            ):
                                accumulated_provider_response["content"].append({})
                            accumulated_provider_response["content"][
                                index
                            ] = content_block.copy()
                        elif chunk["type"] == "content_block_delta":
                            index = chunk.get("index", 0)
                            delta = chunk.get("delta", {})
                            # 确保content数组有足够的位置
                            while (
                                len(accumulated_provider_response["content"]) <= index
                            ):
                                accumulated_provider_response["content"].append({})

                            if delta.get("type") == "text_delta":
                                # 文本增量
                                if (
                                    "text"
                                    not in accumulated_provider_response["content"][
                                        index
                                    ]
                                ):
                                    accumulated_provider_response["content"][index][
                                        "text"
                                    ] = ""
                                accumulated_provider_response["content"][index][
                                    "text"
                                ] += delta.get("text", "")
                            elif delta.get("type") == "thinking_delta":
                                # thinking增量（MiniMax等支持thinking的provider）
                                if (
                                    "thinking"
                                    not in accumulated_provider_response["content"][
                                        index
                                    ]
                                ):
                                    accumulated_provider_response["content"][index][
                                        "thinking"
                                    ] = ""
                                accumulated_provider_response["content"][index][
                                    "thinking"
                                ] += delta.get("thinking", "")
                            elif delta.get("type") == "input_json_delta":
                                # 工具调用参数增量
                                if (
                                    "input"
                                    not in accumulated_provider_response["content"][
                                        index
                                    ]
                                ):
                                    accumulated_provider_response["content"][index][
                                        "input"
                                    ] = {}
                                # 累积JSON增量（这里简化处理，实际可能需要更复杂的JSON合并）
                                partial_json = delta.get("partial_json", "")
                                if partial_json:
                                    try:
                                        parsed = json.loads(partial_json)
                                        # 确保update操作的对象和参数都是字典类型
                                        if isinstance(parsed, dict) and isinstance(
                                            accumulated_provider_response["content"][index].get("input"), dict
                                        ):
                                            accumulated_provider_response["content"][index][
                                                "input"
                                            ].update(parsed)
                                        else:
                                            # 如果类型不匹配，直接设置为解析结果
                                            accumulated_provider_response["content"][index][
                                                "input"
                                            ] = parsed
                                    except json.JSONDecodeError:
                                        # 如果无法解析，保持原状
                                        pass
                        elif chunk["type"] == "message_delta":
                            # 消息元数据更新
                            if "delta" in chunk:
                                delta = chunk["delta"]
                                for key, value in delta.items():
                                    # 特殊处理content字段，避免类型冲突
                                    if key == "content":
                                        # 如果目标是列表而源是其他类型，跳过覆盖以保持流式处理的连续性
                                        if isinstance(accumulated_provider_response.get("content"), list) and not isinstance(value, list):
                                            continue
                                    accumulated_provider_response[key] = value
                            if "usage" in chunk:
                                accumulated_provider_response["usage"] = chunk["usage"]

                    # 通用字段处理
                    if "usage" in chunk:
                        accumulated_provider_response["usage"] = chunk["usage"]
                    if "model" in chunk:
                        accumulated_provider_response["model"] = chunk["model"]
                    if "id" in chunk:
                        accumulated_provider_response["id"] = chunk["id"]

                    # 只对有意义的 chunk 进行转换，避免处理不完整的工具调用参数
                    should_convert = False
                    
                    # OpenAI 格式：检查是否有完整的内容需要转换
                    if "choices" in chunk and chunk["choices"] and len(chunk["choices"]) > 0:
                        choice = chunk["choices"][0]
                        delta = choice.get("delta") or {}

                        # 有角色信息时转换（通常是第一个chunk）
                        if delta.get("role"):
                            should_convert = True
                        # 有文本内容时转换（包括空字符串，但不包括None）
                        elif "content" in delta and delta["content"] is not None:
                            should_convert = True
                        # 有推理内容时转换（GLM特有的reasoning_content）
                        elif "reasoning_content" in delta and delta["reasoning_content"] is not None:
                            should_convert = True
                        # 有工具调用结构时一律转换，确保增量参数能被下游累积与发送
                        elif "tool_calls" in delta and delta["tool_calls"] is not None:
                            should_convert = True
                        # 有结束原因时转换（这会触发工具参数的最终发送）
                        elif choice.get("finish_reason"):
                            should_convert = True
                        
                        # 检查非流式响应（message字段）- GLM有时返回这种格式
                        message = choice.get("message", {})
                        if message:
                            # 有文本内容时转换
                            if "content" in message and message["content"] is not None:
                                should_convert = True
                            # 有工具调用时转换
                            elif message.get("tool_calls"):
                                should_convert = True
                    
                    # Anthropic 格式：检查是否有完整的事件
                    elif "type" in chunk:
                        chunk_type = chunk["type"]
                        # 允许所有事件类型传递给claude_code（包括thinking相关事件）
                        if chunk_type in ["message_start", "content_block_start", "message_delta", "ping", "content_block_stop", "message_stop", "thinking_delta", "signature_delta"]:
                            should_convert = True
                        # content_block_delta 在有文本内容、工具参数或thinking时转换
                        elif chunk_type == "content_block_delta":
                            delta = chunk.get("delta", {})
                            if delta.get("type") in ["text_delta", "input_json_delta", "thinking_delta"]:
                                should_convert = True
                    
                    if should_convert:
                        try:
                            # 详细日志：转换前
                            chunk_preview = json.dumps(chunk, ensure_ascii=False)[:300]
                            logger.debug(f"[流式转换] Provider chunk (前300字符): {chunk_preview}")
                            
                            # 执行转换
                            agent_chunk = agent_converter.to_agent_stream_chunk(chunk)
                            
                            # 详细日志：转换后
                            logger.debug(f"[流式转换] Agent chunk 长度: {len(agent_chunk)}")
                            if agent_chunk.strip():
                                agent_preview = agent_chunk[:200] if len(agent_chunk) < 200 else agent_chunk[:200] + "..."
                                logger.debug(f"[流式转换] Agent chunk 内容(前200字符): {agent_preview}")
                            
                            if agent_chunk.strip():
                                # 记录实际返回给客户端的流式数据
                                actual_stream_data.append(agent_chunk)
                                yield agent_chunk
                            else:
                                logger.debug("[流式转换] Agent chunk 为空，跳过")
                        except Exception as convert_error:
                            logger.error(f"[流式转换] 转换异常: {type(convert_error).__name__}: {str(convert_error)}", exc_info=True)
                            logger.error(f"[流式转换] 问题 chunk: {json.dumps(chunk, ensure_ascii=False)[:500]}")
                            # 不中断流式响应，继续处理下一个chunk
                    else:
                        logger.debug("跳过不完整的chunk转换")
            except Exception as e:
                # 清理未完成的 keepalive 任务
                if '_next_task' in locals() and not _next_task.done():
                    _next_task.cancel()
                # 将上游错误以Anthropic SSE错误事件返回，避免ASGI崩溃
                import traceback
                error_details = traceback.format_exc()

                # 使用logger记录错误信息，避免控制台打印过长的日志
                _safe_err2 = str(e).replace('{', '{{').replace('}', '}}')
                logger.opt(exception=True).error(
                    f"检测到流式提供商错误: error={_safe_err2} error_type={type(e).__name__} "
                    f"provider_format={provider_format} request_id={request_id} "
                    f"task_id={task_id} trace_id={trace_id}"
                )

                # 对于OpenRouter GLM的特殊错误处理
                error_details = str(e)
                if provider_format == "openai" and "openrouter.ai" in str(
                    provider_request.get("model", "")
                ):
                    # 尝试解析OpenRouter的具体错误信息
                    try:
                        import re

                        json_match = re.search(r"\{.*\}", error_details)
                        if json_match:
                            error_info = json.loads(json_match.group())
                            if "provider_body_json" in error_info:
                                provider_error = json.loads(
                                    error_info["provider_body_json"]
                                )
                                error_details = provider_error.get("error", {}).get(
                                    "message", error_details
                                )
                    except:
                        pass

                if agent_format == "anthropic":
                    error_payload = {
                        "type": "error",
                        "error": {
                            "type": "api_error",
                            "message": f"上游LLM服务错误: {error_details}",
                        },
                    }
                    yield f"event: error\ndata: {json.dumps(error_payload, ensure_ascii=False)}\n\n"
                    # 结束事件
                    yield f"event: message_stop\ndata: {json.dumps({'type': 'message_stop'}, ensure_ascii=False)}\n\n"
                else:
                    # 其他agent格式暂不特殊处理，直接结束
                    pass
                # 记录错误并提前返回，避免外层再次raise
                await self.tracer.record_llm_error(
                    request_id=request_id,
                    task_id=task_id,
                    trace_id=trace_id,
                    error=str(e),
                    duration=time.time() - start_time,
                    timestamp=datetime.utcnow(),
                    context={
                        "agent_format": agent_format,
                        "provider_format": provider_format,
                        "provider_request": provider_request,
                        "last_chunk": last_chunk,
                    },
                )
                return

            # 在流正常结束时，如果存在尚未通过流式chunk传递的工具参数，利用累积的provider响应再触发一次转换
            if (
                agent_format == "anthropic"
                and provider_format == "openai"
                and hasattr(agent_converter, "_content_block_started")
                and agent_converter._content_block_started
            ):
                try:
                    # 安全地获取 tool_calls，避免索引越界
                    choices = accumulated_provider_response.get("choices", [])
                    if choices and len(choices) > 0:
                        tool_calls_acc = (
                            choices[0]
                            .get("message", {})
                            .get("tool_calls", [])
                        )
                    else:
                        tool_calls_acc = []
                    
                    if tool_calls_acc:
                        # 构造一个包含汇总 tool_calls 的chunk，促使转换器发送遗漏的 input_json_delta
                        final_tool_chunk = {
                            "choices": [
                                {
                                    "message": {
                                        "content": accumulated_provider_response.get("content", ""),
                                        "tool_calls": tool_calls_acc,
                                    },
                                    # 不设置 finish_reason，先仅发送可能遗漏的参数
                                }
                            ]
                        }
                        agent_chunk = agent_converter.to_agent_stream_chunk(final_tool_chunk)
                        if agent_chunk.strip():
                            actual_stream_data.append(agent_chunk)
                            yield agent_chunk
                except Exception:
                    # 安全兜底：任何异常不影响结束事件的发送
                    pass

            # 在流正常结束时发送结束事件（针对Anthropic格式）
            if agent_format == "anthropic" and hasattr(agent_converter, "_content_block_started") and agent_converter._content_block_started:
                # 确保发送结束事件
                if not hasattr(agent_converter, "_stream_finished") or not agent_converter._stream_finished:
                    # 强制生成结束事件，即使没有finish_reason
                    end_chunk = {
                        "finish_reason": "stop",  # 强制设置finish_reason来触发结束事件
                        "usage": accumulated_provider_response.get("usage", {}),
                        "content": "",  # 空内容，只为触发结束事件
                    }
                    agent_end_chunk = agent_converter.to_agent_stream_chunk(end_chunk)
                    if agent_end_chunk.strip():
                        logger.debug("发送流结束事件")
                        actual_stream_data.append(agent_end_chunk)
                        yield agent_end_chunk

            # 从累积的 provider 响应构建最终的 agent 响应
            if provider_format == "openai":
                # OpenAI 格式：优先使用顶层累积的content
                accumulated_response["content"] = accumulated_provider_response.get("content", "")
                # 如果顶层content为空，尝试从choices[0].message提取
                if not accumulated_response["content"]:
                    choices = accumulated_provider_response.get("choices", [])
                    if choices and len(choices) > 0 and choices[0].get("message"):
                        message = choices[0]["message"]
                        accumulated_response["content"] = message.get("content", "")
            else:
                # Anthropic 格式：从 content 数组提取文本
                for content_block in accumulated_provider_response.get("content", []):
                    if content_block.get("type") == "text":
                        accumulated_response["content"] += content_block.get("text", "")
            
            # 使用统一的 usage 信息
            accumulated_response["usage"] = accumulated_provider_response.get("usage", {})

            # 记录原始Provider响应（流式累积后的完整响应）
            await self.tracer.record_proxy_provider_response(
                request_id=request_id,
                task_id=task_id,
                trace_id=trace_id,
                provider_format=provider_format,
                raw_response=accumulated_provider_response,
                duration=time.time() - start_time,
                timestamp=datetime.utcnow(),
                workspace_dir=workspace_dir,
            )

            # 确保accumulated_response不为None（在使用之前进行检查）
            if accumulated_response is None:
                accumulated_response = {"content": "", "usage": {}}
                logger.warning("accumulated_response 为 None，已重新初始化")

            # 记录实际返回给客户端的流式响应数据
            # 提取 reasoning_content（从 accumulated_provider_response 中获取）
            reasoning_content = ""
            if provider_format == "anthropic" and isinstance(accumulated_provider_response.get("content"), list):
                # Anthropic格式：从content blocks中提取thinking
                for block in accumulated_provider_response.get("content", []):
                    if isinstance(block, dict) and block.get("type") == "thinking":
                        reasoning_content = block.get("thinking", "")
                        break
            elif provider_format == "openai":
                # OpenAI格式：从顶层的reasoning_content字段提取
                reasoning_content = accumulated_provider_response.get("reasoning_content", "")
            
            await self.tracer.record_agent_response(
                request_id=request_id,
                task_id=task_id,
                trace_id=trace_id,
                agent_format=agent_format,
                raw_response={
                    "type": "streaming",
                    "stream_data": actual_stream_data,
                    "content": accumulated_response.get("content", ""),
                    "reasoning_content": reasoning_content if reasoning_content else None,
                    "usage": accumulated_response.get("usage", {}),
                },
                duration=time.time() - start_time,
                timestamp=datetime.utcnow(),
                workspace_dir=workspace_dir,
                agent_framework=agent_framework,
                agent_version=agent_version,
            )

            duration = time.time() - start_time
                
            logger.debug(
                f"流式LLM请求处理完成 request_id={request_id} duration={duration} "
                f"content_length={len(accumulated_response.get('content', ''))} "
                f"input_tokens={(accumulated_response.get('usage') or {}).get('input_tokens', 0)} "
                f"output_tokens={(accumulated_response.get('usage') or {}).get('output_tokens', 0)}"
            )

        except Exception as e:
            duration = time.time() - start_time

            # 确保accumulated_response不为None（最后的异常处理安全检查）
            if 'accumulated_response' not in locals() or accumulated_response is None:
                accumulated_response = {"content": "", "usage": {}}
                logger.debug("在最终异常处理中重新初始化 accumulated_response")

            _safe_err3 = str(e).replace('{', '{{').replace('}', '}}')
            logger.opt(exception=True).error(
                f"流式LLM请求处理失败 request_id={request_id} error={_safe_err3} duration={duration} "
                f"agent_format={agent_format} provider_format={provider_format}"
            )

            # 记录错误轨迹
            await self.tracer.record_llm_error(
                request_id=request_id,
                task_id=task_id,
                trace_id=trace_id,
                error=str(e),
                duration=duration,
                timestamp=datetime.utcnow(),
                context={
                    "agent_format": agent_format,
                    "provider_format": provider_format,
                },
            )

            raise

    def _ensure_provider_response_structure(self, accumulated_provider_response: Dict[str, Any]) -> None:
        """确保accumulated_provider_response的结构完整性"""
        # 结构修改计数，只在有变化时记录
        changes_made = []

        if "choices" not in accumulated_provider_response:
            accumulated_provider_response["choices"] = []
            changes_made.append("创建choices数组")

        if len(accumulated_provider_response["choices"]) == 0:
            accumulated_provider_response["choices"].append(
                {"message": {"content": "", "tool_calls": []}}
            )
            changes_made.append("添加第一个choice")

        choice = accumulated_provider_response["choices"][0]
        if "message" not in choice:
            choice["message"] = {"content": "", "tool_calls": []}
            changes_made.append("创建message对象")

        message = choice["message"]
        if "tool_calls" not in message:
            message["tool_calls"] = []
            changes_made.append("创建tool_calls数组")
        if "content" not in message:
            message["content"] = ""
            changes_made.append("设置content字段")

        # 只在有结构变化时记录日志
        if changes_made:
            logger.debug(f"结构完整性修复 changes={changes_made}")

    async def _call_llm_provider(
        self, provider_format: str, request_data: Dict[str, Any], request_id: str
    ) -> Dict[str, Any]:
        """调用LLM Provider"""
        provider_config = get_config().get_provider(provider_format)
        if not provider_config:
            raise ValueError(f"未配置的Provider: {provider_format}")

        client = client_manager.get_client(provider_config)
        return await client.create_completion(request_data)

    async def _call_llm_provider_stream(
        self, provider_format: str, request_data: Dict[str, Any], request_id: str
    ) -> AsyncGenerator[Dict[str, Any], None]:
        """调用LLM Provider流式接口"""
        provider_config = get_config().get_provider(provider_format)
        if not provider_config:
            raise ValueError(f"未配置的Provider: {provider_format}")

        client = client_manager.get_client(provider_config)
        async for chunk in client.create_completion_stream(request_data):
            yield chunk

    def get_supported_formats(self) -> Dict[str, list]:
        """获取支持的格式列表"""
        return {
            "agent_formats": self.supported_formats,
            "provider_formats": self.supported_formats,
        }

    async def health_check(self) -> Dict[str, Any]:
        """健康检查"""
        return {
            "status": "healthy",
            "timestamp": datetime.utcnow().isoformat(),
            "supported_formats": self.get_supported_formats(),
        }
