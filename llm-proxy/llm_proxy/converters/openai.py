"""
OpenAI格式转换器
"""

from typing import Dict, Any, List, Optional
import json
from llm_proxy.converters.base import BaseConverter
from llm_proxy.config import get_config


class OpenAIConverter(BaseConverter):
    """OpenAI格式转换器"""

    def from_agent_format(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """从OpenAI Agent格式转换为标准格式"""
        # OpenAI格式作为标准格式之一
        return self._normalize_openai_request(data)

    def to_agent_format(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """从标准格式转换为OpenAI Agent格式"""
        return self._build_openai_response(data)

    def to_agent_stream_chunk(self, chunk: Dict[str, Any]) -> str:
        """从标准格式转换为Agent流式响应块"""
        return f"data: {json.dumps(chunk, ensure_ascii=False)}\n\n"

    def to_provider_format(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """从标准格式转换为OpenAI Provider格式"""
        # 将Anthropic风格的system参数转换为OpenAI的消息格式
        openai_data = data.copy()

        # 处理 thinking 参数
        # Anthropic 的 thinking 参数需要从请求中移除
        has_thinking = "thinking" in openai_data and openai_data.get("thinking") is not None
        if "thinking" in openai_data:
            openai_data.pop("thinking")
        
        # 如果原始请求没有 thinking 参数（或为 null），添加 chat_template_kwargs 禁用 thinking
        # GPT / kimi 模型不支持 chat_template_kwargs，跳过注入
        _model_name = openai_data.get("model", "")
        _is_gpt = "gpt" in _model_name.lower()
        _is_kimi = "kimi" in _model_name.lower()
        if not has_thinking and not _is_gpt and not _is_kimi:
            if "chat_template_kwargs" not in openai_data:
                openai_data["chat_template_kwargs"] = {}
            openai_data["chat_template_kwargs"]["enable_thinking"] = False
        
        # 如果有system字段，需要将其转换为messages中的第一个消息
        if "system" in openai_data:
            system_content = openai_data.pop("system")
            messages = openai_data.get("messages")
            if not isinstance(messages, list):
                messages = []
            # 在消息列表开头插入system消息
            system_message = {"role": "system", "content": system_content}
            openai_data["messages"] = [system_message] + messages

        # 处理Anthropic格式的assistant消息，转换tool_use为tool_calls
        if "messages" in openai_data and isinstance(openai_data["messages"], list):
            converted_messages = []
            for msg in openai_data["messages"]:
                if isinstance(msg, dict) and msg.get("role") == "assistant":
                    converted_msg = self._convert_anthropic_assistant_message(msg)
                    converted_messages.append(converted_msg)
                else:
                    # 处理其他消息的content规范化
                    msg_copy = msg.copy()
                    content_value = msg_copy.get("content")

                    if isinstance(content_value, list):
                        # 检查是否包含tool_result块
                        tool_result_blocks = [
                            block
                            for block in content_value
                            if isinstance(block, dict)
                            and block.get("type") == "tool_result"
                        ]

                        if tool_result_blocks and len(tool_result_blocks) > 0:
                            # 为每个tool_result创建一个单独的tool响应消息
                            for tool_result in tool_result_blocks:
                                tool_use_id = (
                                    tool_result.get("tool_use_id")
                                    or tool_result.get("tool_call_id")
                                    or tool_result.get("id")
                                )
                                if tool_use_id:
                                    tool_msg = {
                                        "role": "tool",
                                        "tool_call_id": tool_use_id,
                                        "content": self._normalize_tool_result_content([tool_result])
                                    }
                                    converted_messages.append(tool_msg)
                            continue

                        has_tool_result = any(
                            isinstance(block, dict)
                            and block.get("type") == "tool_result"
                            for block in content_value
                        )

                        if has_tool_result:
                            normalized_blocks = []
                            for block in content_value:
                                if not isinstance(block, dict):
                                    # 保留原始非字典项为文本块
                                    normalized_blocks.append(
                                        {"type": "text", "text": str(block)}
                                    )
                                    continue

                                block_type = block.get("type")
                                if block_type == "tool_result":
                                    tool_use_id = (
                                        block.get("tool_use_id")
                                        or block.get("tool_call_id")
                                        or block.get("id")
                                    )

                                    if tool_use_id:
                                        normalized_block = {
                                            "type": "tool_result",
                                            "tool_use_id": tool_use_id,
                                            "content": block.get("content", ""),
                                        }
                                        if "is_error" in block:
                                            normalized_block["is_error"] = block["is_error"]
                                        if "status" in block:
                                            normalized_block["status"] = block["status"]
                                        normalized_blocks.append(normalized_block)
                                    else:
                                        normalized_blocks.append(
                                            {"type": "text", "text": self._normalize_content_to_text(block)}
                                        )
                                else:
                                    # 保留其他分块（例如text）
                                    normalized_blocks.append(block)

                            msg_copy["content"] = normalized_blocks
                        else:
                            # 没有tool_result，规范化为文本
                            msg_copy["content"] = self._normalize_content_to_text(content_value)
                    elif isinstance(content_value, dict):
                        msg_copy["content"] = self._normalize_content_to_text(content_value)
                    elif isinstance(content_value, str):
                        tool_result_block = self._parse_tool_result_json(content_value)
                        if tool_result_block:
                            msg_copy["role"] = "tool"
                            msg_copy["tool_call_id"] = (
                                tool_result_block.get("tool_use_id")
                                or tool_result_block.get("tool_call_id")
                            )
                            msg_copy["content"] = self._normalize_tool_result_content(
                                [tool_result_block]
                            )
                        else:
                            msg_copy["content"] = content_value
                    else:
                        msg_copy["content"] = self._normalize_content_to_text(content_value)
                    converted_messages.append(msg_copy)
            openai_data["messages"] = converted_messages

        # 兼容OpenAI Chat Completions: 至少需要一条user消息
        # 某些anthropic来源的请求可能只有system而没有user，OpenRouter会返回400
        msgs = openai_data.get("messages")
        has_user = False
        if isinstance(msgs, list):
            for m in msgs:
                if (
                    isinstance(m, dict)
                    and m.get("role") == "user"
                    and (m.get("content") or "") != ""
                ):
                    has_user = True
                    break
        if isinstance(msgs, list) and not has_user:
            # 添加最小user消息以满足协议要求
            openai_data.setdefault("messages", []).append(
                {"role": "user", "content": "Start."}
            )

        # Anthropic tools -> OpenAI tools格式转换
        if "tools" in openai_data and isinstance(openai_data["tools"], list):
            converted_tools = []
            for tool in openai_data["tools"]:
                if isinstance(tool, dict):
                    # Anthropic格式: {"name": "...", "description": "...", "input_schema": {...}}
                    # OpenAI格式: {"type": "function", "function": {"name": "...", "description": "...", "parameters": {...}}}
                    if "name" in tool and "input_schema" not in tool.get(
                        "function", {}
                    ):
                        converted_tool = {
                            "type": "function",
                            "function": {
                                "name": tool.get("name"),
                                "description": tool.get("description", ""),
                                "parameters": tool.get(
                                    "input_schema", {"type": "object"}
                                ),
                            },
                        }
                        converted_tools.append(converted_tool)
                    else:
                        # 已经是OpenAI格式或其他格式，直接保留
                        converted_tools.append(tool)
            openai_data["tools"] = converted_tools

        # 移除一般OpenAI不支持的字段
        unsupported_fields = ["stop_sequences"]
        for field in unsupported_fields:
            openai_data.pop(field, None)

        # 确保字段符合OpenAI规范
        if "stop" not in openai_data and "stop_sequences" in data:
            openai_data["stop"] = data["stop_sequences"]

        # GPT 模型专用处理
        model_name = openai_data.get("model", "")
        is_gpt = "gpt" in model_name.lower()

        # 修复1: max_tokens → max_completion_tokens（GPT-5 系列要求）
        if is_gpt and "max_tokens" in openai_data:
            max_val = max(openai_data.pop("max_tokens"), 16000)
            openai_data["max_completion_tokens"] = max_val

        # 修复2: 注入系统指令，防止 GPT 对模糊指令（如 warmup "count"）问澄清问题
        if is_gpt and "messages" in openai_data:
            gpt_instruction = (
                "CRITICAL INSTRUCTION: You are an AI coding assistant. "
                "Do NOT ask clarifying questions. Do NOT say things like "
                "\"What would you like me to count?\" or \"Could you clarify?\". "
                "If you receive a simple word like \"count\", just respond with a number like \"1\". "
                "For any task, execute it immediately without asking for clarification. "
                "Start writing code right away without exploration or planning phases."
            )
            messages = openai_data.get("messages", [])
            if messages and messages[0].get("role") == "system":
                messages[0]["content"] = gpt_instruction + "\n\n" + messages[0]["content"]
            else:
                openai_data["messages"] = [{"role": "system", "content": gpt_instruction}] + messages

        return openai_data

    def from_provider_format(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """从OpenAI Provider格式转换为标准格式（Anthropic格式）"""
        # 提取OpenAI响应中的关键信息
        if not data:
            raise ValueError("OpenAI response data is None or empty")

        choices = data.get("choices", [])
        if not choices or len(choices) == 0:
            raise ValueError("No choices in OpenAI response")

        try:
            choice = choices[0]
        except (IndexError, TypeError) as e:
            raise ValueError(f"Invalid choices format in OpenAI response: {e}")
        message = choice.get("message", {})

        # 构建Anthropic格式的content blocks
        content_blocks = []

        # 首先添加thinking内容（如果存在reasoning_content字段）
        # 检查两个位置：message级别和data级别
        reasoning_content = message.get("reasoning_content", "") if message else ""
        if not reasoning_content:
            reasoning_content = data.get("reasoning_content", "")
        
        if reasoning_content and reasoning_content.strip():
            content_blocks.append({"type": "thinking", "thinking": reasoning_content})

        # 然后添加文本内容
        text_content = message.get("content") if message else None
        # 重要：即使content为空字符串或只有空白，也要添加（可能是max_tokens=1导致的）
        # 只有当content字段不存在（None）时才跳过
        if text_content is not None:
            content_blocks.append({"type": "text", "text": text_content})

        # 最后添加tool calls（转换为Anthropic格式）
        tool_calls = message.get("tool_calls", []) if message else []
        tool_calls = tool_calls or []  # 确保不为 None
        for tool_call in tool_calls:
            if isinstance(tool_call, dict) and tool_call.get("type") == "function":
                function_data = tool_call.get("function", {})
                try:
                    arguments = json.loads(function_data.get("arguments", "{}"))
                except json.JSONDecodeError:
                    arguments = {"raw_arguments": function_data.get("arguments", "")}

                content_blocks.append({
                    "type": "tool_use",
                    "id": tool_call.get("id", ""),
                    "name": function_data.get("name", ""),
                    "input": arguments,
                })

        # 如果没有content blocks，添加一个空的text block
        if not content_blocks:
            content_blocks.append({"type": "text", "text": ""})

        # 映射finish_reason
        finish_reason = choice.get("finish_reason", "stop")
        stop_reason = {
            "stop": "end_turn",
            "length": "max_tokens",
            "tool_calls": "tool_use",
            "function_call": "tool_use",
        }.get(finish_reason, "end_turn")

        usage_data = data.get("usage", {}) or {}
        usage = {
            "input_tokens": usage_data.get("prompt_tokens", 0),
            "output_tokens": usage_data.get("completion_tokens", 0),
        }

        # 处理缓存token（GLM返回cached_tokens，Claude期望cache_read_input_tokens）
        cached_tokens = usage_data.get("cached_tokens")
        if cached_tokens is not None:
            usage["cache_read_input_tokens"] = cached_tokens

        return {
            "id": data.get("id", "chatcmpl-unknown"),
            "type": "message",
            "role": "assistant",
            "model": data.get("model", get_config().default_big_model),
            "content": content_blocks,
            "stop_reason": stop_reason,
            "stop_sequence": None,
            "usage": usage,
        }

    def from_provider_stream_chunk(self, chunk: Dict[str, Any]) -> Dict[str, Any]:
        """从OpenAI流式响应块转换为标准格式（Anthropic格式）"""
        if not chunk:
            return {}

        # 提取基本信息
        result = {}
        
        # 处理 choices
        choices = chunk.get("choices", [])
        if not choices or len(choices) == 0:
            return result

        try:
            choice = choices[0]
        except (IndexError, TypeError):
            return result
        
        # 检查是流式响应还是非流式响应
        # GLM 有时会返回非流式格式，即使请求了流式
        if "delta" in choice:
            # 流式响应：从 delta 提取
            source = choice.get("delta", {})
        elif "message" in choice:
            # 非流式响应：从 message 提取
            source = choice.get("message", {})
        else:
            return result
        
        # 处理文本内容
        content = source.get("content")
        if content is not None:
            result["content"] = content
            
        # 处理推理内容（单独保留）
        reasoning_content = source.get("reasoning_content")
        if reasoning_content is not None:
            result["reasoning_content"] = reasoning_content

        # 处理工具调用
        tool_calls = source.get("tool_calls")
        if tool_calls:
            result["tool_calls"] = []
            for tool_call in tool_calls:
                if isinstance(tool_call, dict):
                    # OpenAI 流式工具调用格式转换为标准格式
                    converted_tool_call = {
                        "index": tool_call.get("index", 0),
                        "id": tool_call.get("id"),
                        "type": tool_call.get("type", "function")
                    }
                    
                    # 处理 function 字段
                    function = tool_call.get("function")
                    if function:
                        converted_tool_call["function"] = {
                            "name": function.get("name"),
                            "arguments": function.get("arguments", "")
                        }
                    
                    result["tool_calls"].append(converted_tool_call)

        # 处理 finish_reason
        finish_reason = choice.get("finish_reason")
        if finish_reason:
            result["finish_reason"] = finish_reason

        # 处理 usage（通常在最后一个 chunk 中）
        # 兼容性处理：某些provider可能返回 usage: null
        usage = chunk.get("usage")
        if usage and isinstance(usage, dict):
            result["usage"] = {
                "input_tokens": usage.get("prompt_tokens", 0),
                "output_tokens": usage.get("completion_tokens", 0),
            }
            
            # 处理缓存token
            cached_tokens = usage.get("cached_tokens")
            if cached_tokens is not None:
                result["usage"]["cache_read_input_tokens"] = cached_tokens

        # 传递其他重要字段
        for field in ["id", "model", "created"]:
            if field in chunk:
                result[field] = chunk[field]

        return result

    def _normalize_content_to_text(self, content: Any) -> str:
        """规范化消息内容：将可能的列表/对象内容压平为字符串"""
        if content is None:
            return ""
        if isinstance(content, str):
            return content
        if isinstance(content, list):
            parts: List[str] = []
            for item in content:
                if isinstance(item, dict):
                    # 优先读取text字段
                    if isinstance(item.get("text"), str):
                        parts.append(item["text"])
                    elif item.get("type") == "text" and isinstance(
                        item.get("content"), str
                    ):
                        parts.append(item["content"])
                    else:
                        # 保底：序列化为简短字符串
                        try:
                            parts.append(json.dumps(item, ensure_ascii=False))
                        except Exception:
                            parts.append(str(item))
                else:
                    parts.append(str(item))
            return "".join(parts)
        if isinstance(content, dict):
            if isinstance(content.get("text"), str):
                return content["text"]
            try:
                return json.dumps(content, ensure_ascii=False)
            except Exception:
                return str(content)
        return str(content)

    def _normalize_tool_result_content(
        self, blocks: List[Dict[str, Any]]
    ) -> str:
        """将tool_result内容列表规范化为OpenAI期望的字符串"""
        parts: List[str] = []
        for block in blocks:
            content = block.get("content", "")
            if isinstance(content, str):
                parts.append(content)
            else:
                try:
                    parts.append(json.dumps(content, ensure_ascii=False))
                except Exception:
                    parts.append(str(content))
        return "\n".join(part for part in parts if part)

    def _parse_tool_result_json(self, content: str) -> Optional[Dict[str, Any]]:
        """尝试解析字符串形式的tool_result块"""
        try:
            parsed = json.loads(content)
        except (TypeError, ValueError):
            return None

        if not isinstance(parsed, dict):
            return None

        if parsed.get("type") != "tool_result":
            return None

        tool_use_id = (
            parsed.get("tool_use_id")
            or parsed.get("tool_call_id")
            or parsed.get("id")
        )
        if not tool_use_id:
            return None

        normalized: Dict[str, Any] = {
            "type": "tool_result",
            "tool_use_id": tool_use_id,
            "content": parsed.get("content", ""),
        }

        if "is_error" in parsed:
            normalized["is_error"] = parsed["is_error"]
        if "status" in parsed:
            normalized["status"] = parsed["status"]

        return normalized

    def _convert_anthropic_assistant_message(self, msg: Dict[str, Any]) -> Dict[str, Any]:
        """转换Anthropic格式的assistant消息为OpenAI格式"""
        converted_msg = {"role": "assistant"}
        text_parts = []
        tool_calls = []
        reasoning_parts = []

        content = msg.get("content")
        if content is None:
            return {"role": "assistant", "content": None}

        if isinstance(content, str):
            converted_msg["content"] = content
            return converted_msg

        # 处理Anthropic格式的content数组
        if isinstance(content, list):
            for block in content:
                if isinstance(block, dict):
                    block_type = block.get("type")
                    if block_type == "text":
                        text_parts.append(block.get("text", ""))
                    elif block_type == "thinking":
                        # 提取thinking内容作为reasoning_content
                        reasoning_parts.append(block.get("thinking", ""))
                    elif block_type == "tool_use":
                        # Anthropic格式: {"type": "tool_use", "id": "...", "name": "...", "input": {...}}
                        # OpenAI格式: {"id": "...", "type": "function", "function": {"name": "...", "arguments": "..." }}
                        tool_calls.append({
                            "id": block.get("id", ""),
                            "type": "function",
                            "function": {
                                "name": block.get("name", ""),
                                "arguments": json.dumps(block.get("input", {}), ensure_ascii=False),
                            },
                        })

        # 设置content
        if text_parts:
            converted_msg["content"] = "".join(text_parts)
        else:
            converted_msg["content"] = None

        # 设置reasoning_content（将thinking blocks合并）
        if reasoning_parts:
            converted_msg["reasoning_content"] = "\n".join(reasoning_parts)

        # 设置tool_calls
        if tool_calls:
            converted_msg["tool_calls"] = tool_calls

        return converted_msg

    def _normalize_openai_request(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """标准化OpenAI请求格式"""
        # 保留所有原始参数，只处理必要的转换
        normalized = data.copy()
        
        # 确保必要字段有默认值
        if "model" not in normalized:
            normalized["model"] = get_config().default_big_model
        if "messages" not in normalized:
            normalized["messages"] = []
        if get_config().force_temperature is not None:
            normalized["temperature"] = get_config().force_temperature
        elif "temperature" not in normalized:
            normalized["temperature"] = 1.0
        if get_config().force_stream:
            normalized["stream"] = True
        elif "stream" not in normalized:
            normalized["stream"] = False
        
        # 处理 max_tokens：使用配置中的限制来验证和调整
        if "max_tokens" in normalized:
            requested_max_tokens = normalized["max_tokens"]
            normalized["max_tokens"] = max(
                min(requested_max_tokens, get_config().max_tokens_limit),
                get_config().min_tokens_limit
            )
        else:
            normalized["max_tokens"] = get_config().max_tokens_limit
        
        return normalized

    def _build_openai_response(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """构建OpenAI响应格式"""
        message = {
            "role": "assistant",
            "content": data.get("content", ""),
        }

        # 处理tool_calls
        tool_calls = data.get("tool_calls")
        if tool_calls:
            # 如果tool_calls是Anthropic格式的，需要转换
            if isinstance(tool_calls, list) and len(tool_calls) > 0:
                converted_tool_calls = []
                for tool_call in tool_calls:
                    if isinstance(tool_call, dict):
                        # 检查是否已经是OpenAI格式
                        if "type" in tool_call and "function" in tool_call:
                            converted_tool_calls.append(tool_call)
                        # 检查是否是Anthropic格式
                        elif "type" in tool_call and tool_call.get("type") == "tool_use":
                            # Anthropic格式转换为OpenAI格式
                            converted_tool_calls.append({
                                "id": tool_call.get("id", ""),
                                "type": "function",
                                "function": {
                                    "name": tool_call.get("name", ""),
                                    "arguments": json.dumps(tool_call.get("input", {}), ensure_ascii=False),
                                },
                            })
                        else:
                            # 其他格式，直接保留
                            converted_tool_calls.append(tool_call)
                if converted_tool_calls:
                    message["tool_calls"] = converted_tool_calls

        return {
            "id": data.get("id", "chatcmpl-unknown"),
            "object": "chat.completion",
            "created": data.get("created", 0),
            "model": data.get("model", get_config().default_big_model),
            "choices": [
                {
                    "index": 0,
                    "message": message,
                    "finish_reason": data.get("finish_reason", "stop"),
                }
            ],
            "usage": {
                "prompt_tokens": data.get("usage", {}).get("input_tokens", 0),
                "completion_tokens": data.get("usage", {}).get("output_tokens", 0),
                "total_tokens": (
                    data.get("usage", {}).get("input_tokens", 0)
                    + data.get("usage", {}).get("output_tokens", 0)
                ),
            },
        }
