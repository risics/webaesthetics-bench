"""
Anthropic格式转换器
"""

import json
import time
from typing import Dict, Any, Optional
from loguru import logger
from llm_proxy.converters.base import BaseConverter
from llm_proxy.config import get_config


class AnthropicConverter(BaseConverter):
    """Anthropic格式转换器"""

    def from_agent_format(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """从Anthropic Agent格式转换为标准格式"""
        # Anthropic格式与Claude Code格式相同
        return self._normalize_anthropic_request(data)

    def to_agent_format(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """从标准格式转换为Anthropic Agent格式"""
        # 检查是否已经是完整正确的Anthropic格式
        if (
            data.get("type") == "message"
            and isinstance(data.get("content"), list)
            and data.get("role") == "assistant"
            and "usage" in data
            and "stop_reason" in data
        ):
            return data

        # 否则进行完整的格式转换
        return self._build_anthropic_response(data)

    def to_provider_format(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """从标准格式转换为Anthropic Provider格式"""
        # 标准化请求格式，处理工具结果消息
        return self._normalize_anthropic_request(data)

    def from_provider_format(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """从Anthropic Provider格式转换为标准格式"""
        # 直接返回，不过滤thinking内容（claude_code需要thinking内容）
        return data

    def _normalize_anthropic_request(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """标准化Anthropic请求格式"""
        # 保留所有原始参数，只处必要的转换
        normalized = data.copy()
        
        # 确保必要字段有默认值
        if "model" not in normalized:
            normalized["model"] = get_config().default_big_model
        if "temperature" not in normalized:
            normalized["temperature"] = 1.0
        if "stream" not in normalized:
            normalized["stream"] = False
        
        # 标准化 messages（处理工具结果等）
        if "messages" in normalized:
            normalized["messages"] = self._normalize_messages(normalized["messages"])
        else:
            normalized["messages"] = []
        
        return normalized

    def _normalize_messages(self, messages: list) -> list:
        """标准化消息格式，处理工具结果消息"""
        normalized_messages = []

        for msg in messages:
            # 如果消息已经是正确的Anthropic格式（content是数组），需要进一步处理
            if isinstance(msg.get("content"), list):
                # 处理数组中的工具结果格式
                normalized_content = []
                for content_block in msg["content"]:
                    if isinstance(content_block, dict):
                        block_type = content_block.get("type")

                        if block_type == "tool_result":
                            tool_use_id = (
                                content_block.get("tool_use_id")
                                or content_block.get("tool_call_id")
                                or content_block.get("id")
                            )

                            if tool_use_id:
                                normalized_block = {
                                    "type": "tool_result",
                                    "tool_use_id": tool_use_id,
                                    "content": content_block.get("content", ""),
                                }

                                # 保留错误标记等附加信息
                                if "is_error" in content_block:
                                    normalized_block["is_error"] = content_block["is_error"]
                                if "status" in content_block:
                                    normalized_block["status"] = content_block["status"]

                                normalized_content.append(normalized_block)
                            else:
                                # 无有效ID时降级为文本块，避免发送非法tool_result
                                normalized_content.append(
                                    {
                                        "type": "text",
                                        "text": str(content_block.get("content", "")),
                                    }
                                )
                        else:
                            # 其他类型的content block直接保留（包括thinking）
                            normalized_content.append(content_block)
                    else:
                        # 如果不是字典，转换为text block
                        normalized_content.append({"type": "text", "text": str(content_block)})

                normalized_msg = {
                    "role": msg.get("role", "user"),
                    "content": normalized_content
                }
                normalized_messages.append(normalized_msg)
                continue

            # 处理字符串格式的content
            content = msg.get("content", "")
            if isinstance(content, str):
                # 尝试解析工具结果JSON
                if self._is_tool_result_json(content):
                    tool_result = self._parse_tool_result_json(content)
                    if tool_result:
                        # 转换为Anthropic格式的tool_result content block
                        normalized_msg = {
                            "role": msg.get("role", "user"),
                            "content": [tool_result]
                        }
                        normalized_messages.append(normalized_msg)
                        continue

            # 默认情况下，将字符串content转换为text content block
            normalized_msg = {
                "role": msg.get("role", "user"),
                "content": [{"type": "text", "text": str(content)}]
            }
            normalized_messages.append(normalized_msg)

        return normalized_messages

    def _is_tool_result_json(self, content: str) -> bool:
        """检查字符串是否是工具结果JSON"""
        try:
            import json

            parsed = json.loads(content)
            if not isinstance(parsed, dict):
                return False

            if parsed.get("type") != "tool_result":
                return False

            tool_use_id = (
                parsed.get("tool_use_id")
                or parsed.get("tool_call_id")
                or parsed.get("id")
            )

            return tool_use_id is not None
        except (json.JSONDecodeError, TypeError):
            return False

    def _parse_tool_result_json(self, content: str) -> Optional[Dict[str, Any]]:
        """解析工具结果JSON并转换为Anthropic格式"""
        try:
            import json
            parsed = json.loads(content)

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
        except (json.JSONDecodeError, TypeError, KeyError):
            pass

        return None

    def _build_anthropic_response(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """构建Anthropic响应格式"""
        content_blocks = []

        # 检查content是否已经是Anthropic格式的数组
        if isinstance(data.get("content"), list):
            # content已经是标准的Anthropic格式数组，直接使用
            content_blocks = data["content"]
        else:
            # 首先添加thinking内容（如果存在reasoning_content字段）
            # 检查OpenAI格式的reasoning_content
            reasoning_content = ""
            if data.get("choices") and len(data["choices"]) > 0:
                # OpenAI格式：从choices[0].message.reasoning_content提取
                message = data["choices"][0].get("message", {})
                reasoning_content = message.get("reasoning_content", "")
            elif data.get("reasoning_content"):
                # 直接的reasoning_content字段
                reasoning_content = data["reasoning_content"]
            
            if reasoning_content and reasoning_content.strip():
                content_blocks.append({"type": "thinking", "thinking": reasoning_content})
            
            # 然后添加文本内容 - 处理OpenAI标准格式
            content_text = ""
            has_content = False
            if data.get("content"):
                # 直接的content字段
                content_text = data["content"]
                has_content = True
            elif data.get("choices") and len(data["choices"]) > 0:
                # OpenAI格式：从choices[0].message.content提取
                message = data["choices"][0].get("message", {})
                content_text = message.get("content", "")
                has_content = content_text is not None
            
            # 重要：即使content为空字符串或只有空白，也要添加（可能是max_tokens导致的）
            # 只有当content字段不存在（None）时才跳过
            if has_content:
                content_blocks.append({"type": "text", "text": content_text if content_text else ""})
            
            # 检查OpenAI格式中的工具调用
            if data.get("choices") and len(data["choices"]) > 0:
                message = data["choices"][0].get("message", {})
                tool_calls_in_message = message.get("tool_calls", [])
                if tool_calls_in_message:
                    for tool_call in tool_calls_in_message:
                        if isinstance(tool_call, dict) and tool_call.get("type") == "function":
                            function_info = tool_call.get("function", {})
                            tool_name = function_info.get("name", "")
                            tool_arguments = function_info.get("arguments", "{}")
                            
                            # 解析arguments（OpenAI返回JSON字符串）
                            try:
                                if isinstance(tool_arguments, str):
                                    import json
                                    parsed_args = json.loads(tool_arguments)
                                else:
                                    parsed_args = tool_arguments
                            except (json.JSONDecodeError, TypeError):
                                parsed_args = {}
                            
                            content_blocks.append(
                                {
                                    "type": "tool_use",
                                    "id": tool_call.get("id", ""),
                                    "name": tool_name,
                                    "input": parsed_args,
                                }
                            )

        # 添加工具调用（只有当content不是数组时才需要）
        if data.get("tool_calls") and not isinstance(data.get("content"), list):
            for tool_call in data["tool_calls"]:
                # 处理OpenAI格式的工具调用
                if isinstance(tool_call, dict) and "function" in tool_call:
                    function_info = tool_call.get("function", {})
                    tool_name = function_info.get("name", "")
                    tool_arguments = function_info.get("arguments", "{}")

                    # 解析arguments（OpenAI返回JSON字符串）
                    try:
                        if isinstance(tool_arguments, str):
                            import json

                            parsed_args = json.loads(tool_arguments)
                        else:
                            parsed_args = tool_arguments
                    except (json.JSONDecodeError, TypeError):
                        parsed_args = {}

                    content_blocks.append(
                        {
                            "type": "tool_use",
                            "id": tool_call.get("id", ""),
                            "name": tool_name,
                            "input": parsed_args,
                        }
                    )
                else:
                    # 处理已经是标准格式的工具调用
                    content_blocks.append(
                        {
                            "type": "tool_use",
                            "id": tool_call.get("id", ""),
                            "name": tool_call.get("name", ""),
                            "input": tool_call.get("arguments", {}),
                        }
                    )

        # 提取usage信息 - 处理OpenAI标准格式
        usage_info = {"input_tokens": 0, "output_tokens": 0}
        if data.get("usage"):
            usage_data = data["usage"]
            # 处理OpenAI格式的usage字段名映射
            usage_info = {
                "input_tokens": usage_data.get("input_tokens", usage_data.get("prompt_tokens", 0)),
                "output_tokens": usage_data.get("output_tokens", usage_data.get("completion_tokens", 0)),
            }
        
        # 提取finish_reason - 处理OpenAI标准格式
        finish_reason = "end_turn"
        if data.get("finish_reason"):
            finish_reason = data["finish_reason"]
        elif data.get("choices") and len(data["choices"]) > 0:
            choice_finish_reason = data["choices"][0].get("finish_reason")
            if choice_finish_reason == "stop":
                finish_reason = "end_turn"
            elif choice_finish_reason == "length":
                finish_reason = "max_tokens"
            elif choice_finish_reason == "tool_calls":
                finish_reason = "tool_use"
            else:
                finish_reason = choice_finish_reason or "end_turn"

        return {
            "id": data.get("id", "msg_unknown"),
            "type": "message",
            "role": "assistant",
            "model": data.get("model", "claude-sonnet-4-20250514"),  # 使用原始模型名或默认值
            "content": content_blocks,
            "stop_reason": finish_reason,
            "stop_sequence": None,
            "usage": usage_info,
        }

    def __init__(self):
        """初始化转换器，每个流式请求创建独立实例"""
        super().__init__()
        # 流式状态变量（每个实例独立维护一个流的状态）
        self._stream_started = False
        self._content_block_started = False
        self._thinking_block_started = False
        self._thinking_block_sent = False
        self._message_id = None
        self._accumulated_content = ""
        self._accumulated_reasoning = ""
        self._tool_calls = {}
        self._content_blocks_count = 0
        self._stream_finished = False
        self._total_input_tokens = 0
        self._total_output_tokens = 0
        self._total_cache_read_tokens = 0
    
    def set_stream_input_tokens(self, input_tokens: int, cache_read_tokens: int = 0):
        """
        设置流式响应的输入 token 数（在流式响应开始前调用）
        
        Args:
            input_tokens: 输入 token 总数
            cache_read_tokens: 缓存命中的 token 数
        """
        self._total_input_tokens = input_tokens
        self._total_cache_read_tokens = cache_read_tokens

    # 流式：将Provider分块转换为Anthropic Agent期望的SSE事件行
    def to_agent_stream_chunk(self, chunk: Dict[str, Any]) -> str:
        """
        兼容三种来源的流式分块：
        - 标准格式的chunk（from_provider_stream_chunk转换后）：转换为Anthropic SSE事件序列
        - OpenAI风格的chunk（包含choices/delta）：转换为Anthropic SSE事件序列
        - Anthropic原生chunk（包含type等字段）：直接包装为SSE事件行
        """
        # 重要：如果流已经结束（已发送 message_stop），则忽略后续的所有 chunk
        if self._stream_finished:
            logger.debug("[Anthropic转换器] 流已结束，忽略后续chunk")
            return ""
        
        # 调试日志：记录输入chunk的类型
        chunk_keys = list(chunk.keys())
        logger.debug(f"[Anthropic转换器] 输入chunk keys: {chunk_keys}")
        
        # 情况一：Anthropic原生事件（来自anthropic provider）
        if "type" in chunk and "choices" not in chunk and "content" not in chunk and "tool_calls" not in chunk:
            logger.debug(f"[Anthropic转换器] 识别为Anthropic原生事件: {chunk.get('type')}")
            event_type = chunk.get("type")
            # 直接将provider的数据作为data输出，确保双换行分隔
            return (
                f"event: {event_type}\n"
                f"data: {json.dumps(chunk, ensure_ascii=False)}\n\n"
            )

        # 情况二：标准格式事件（来自 from_provider_stream_chunk 转换）
        if "content" in chunk or "reasoning_content" in chunk or "tool_calls" in chunk or "finish_reason" in chunk:
            logger.debug("[Anthropic转换器] 识别为标准格式事件")
            # 标准格式：直接提取字段
            content_text = chunk.get("content", "")
            reasoning_text = chunk.get("reasoning_content", "")
            tool_calls = chunk.get("tool_calls", [])
            tool_calls = tool_calls or []  # 确保不为 None
            finish_reason = chunk.get("finish_reason")
        
        # 情况三：OpenAI风格事件（来自openai provider，向后兼容）
        elif "choices" in chunk:
            logger.debug("[Anthropic转换器] 识别为OpenAI风格事件")
            choices = chunk.get("choices")
            if not choices or len(choices) == 0:
                logger.debug("[Anthropic转换器] choices为空，返回空字符串")
                return ""

            try:
                choice = choices[0] or {}
            except (IndexError, TypeError):
                logger.debug("[Anthropic转换器] 无法获取choice[0]，返回空字符串")
                return ""
            
            # 检查是流式响应（delta非null）还是非流式响应（message字段）
            # 注意：OpenAI SDK解析chat.completion时会产生delta=null，需用 is not None 判断
            if choice.get("delta") is not None:
                logger.debug("[Anthropic转换器] 从delta提取内容")
                # 流式响应：从 delta 提取
                delta = choice.get("delta", {}) or {}
                finish_reason = choice.get("finish_reason")
                content_text = delta.get("content", "") if delta else ""
                reasoning_text = delta.get("reasoning_content", "") if delta else ""
                tool_calls = delta.get("tool_calls", []) if delta else []
                
                # 详细日志
                logger.debug(f"[Anthropic转换器] Delta内容 - content: {content_text is not None}, reasoning: {reasoning_text is not None}, tool_calls: {len(tool_calls) if tool_calls else 0}, finish: {finish_reason}")
            elif "message" in choice:
                # 非流式响应：从 message 提取（GLM 有时返回这种格式）
                message = choice.get("message", {}) or {}
                finish_reason = choice.get("finish_reason")
                content_text = message.get("content", "") if message else ""
                reasoning_text = message.get("reasoning_content", "") if message else ""
                tool_calls = message.get("tool_calls", []) if message else []
            else:
                # 既没有 delta 也没有 message
                return ""
            
            tool_calls = tool_calls or []  # 确保不为 None
        else:
            return ""

        events = []

        # 第一个chunk: 生成message_start和content_block_start
        if not self._stream_started:
            self._stream_started = True
            # 生成符合Anthropic格式的消息ID
            original_id = chunk.get("id", "")
            if original_id.startswith("chatcmpl-"):
                # 将GLM的chatcmpl-xxx转换为msg_xxx格式
                self._message_id = f"msg_{original_id[9:]}"
            else:
                self._message_id = f"msg_{int(time.time() * 1000)}"

            # message_start事件 - 确保与参考项目格式完全一致
            message_start = {
                "type": "message_start",
                "message": {
                    "id": self._message_id,
                    "type": "message", 
                    "role": "assistant",
                    "model": "claude-sonnet-4-20250514",
                    "content": [],
                    "stop_reason": None,
                    "stop_sequence": None,
                    "usage": {"input_tokens": 0, "output_tokens": 0},
                },
            }
            
            events.append(
                f"event: message_start\n"
                f"data: {json.dumps(message_start, ensure_ascii=False)}\n\n"
            )

            # ping事件 - 与原生Anthropic保持一致
            ping = {"type": "ping"}
            
            events.append(
                f"event: ping\n" f"data: {json.dumps(ping, ensure_ascii=False)}\n\n"
            )

            # 注意：content_block_start 会在有内容时才发送
            # 这样可以正确处理 thinking 和 text 的顺序

        # 处理thinking内容（reasoning_content）- 必须在text之前
        if reasoning_text and not self._thinking_block_started:
            # 开始thinking block（索引0）
            self._thinking_block_started = True
            self._content_blocks_count = 0
            
            thinking_block_start = {
                "type": "content_block_start",
                "index": 0,
                "content_block": {"type": "thinking", "thinking": ""},
            }
            
            events.append(
                f"event: content_block_start\n"
                f"data: {json.dumps(thinking_block_start, ensure_ascii=False)}\n\n"
            )
        
        # 发送thinking增量
        if reasoning_text and self._thinking_block_started:
            self._accumulated_reasoning += reasoning_text
            thinking_delta = {
                "type": "content_block_delta",
                "index": 0,
                "delta": {"type": "thinking_delta", "thinking": reasoning_text},
            }
            
            events.append(
                f"event: content_block_delta\n"
                f"data: {json.dumps(thinking_delta, ensure_ascii=False)}\n\n"
            )
        
        # 如果thinking已完成（没有更多reasoning_text）但text block还未开始，需要关闭thinking并开始text
        if content_text and self._thinking_block_started and not self._thinking_block_sent:
            # 关闭thinking block
            thinking_stop = {"type": "content_block_stop", "index": 0}
            events.append(
                f"event: content_block_stop\n"
                f"data: {json.dumps(thinking_stop, ensure_ascii=False)}\n\n"
            )
            self._thinking_block_sent = True
            self._content_blocks_count = 1  # text block将是索引1
        
        # 如果还没开始text block，现在开始
        # 注意：不要为空白内容（只有换行符）创建 text block，等待有实际内容
        if content_text and not self._content_block_started:
            # 只有在内容不是纯空白时才创建 text block
            # 这样可以避免在 thinking 之前创建空的 text block
            if content_text.strip() or self._thinking_block_sent:
                # 如果没有thinking，text block是索引0；否则是索引1
                text_index = self._content_blocks_count if self._thinking_block_sent else 0
                if not self._thinking_block_sent and not self._thinking_block_started:
                    # 确实没有thinking，text是索引0
                    self._content_blocks_count = 0
                
                content_block_start = {
                    "type": "content_block_start",
                    "index": text_index,
                    "content_block": {"type": "text", "text": ""},
                }
                
                events.append(
                    f"event: content_block_start\n"
                    f"data: {json.dumps(content_block_start, ensure_ascii=False)}\n\n"
                )
                self._content_block_started = True

        # 处理内容增量 - 只发送非空内容，与原生Anthropic格式对齐
        if content_text and self._content_block_started:
            # text block的索引：如果有thinking则是1，否则是0
            text_index = 1 if self._thinking_block_sent else 0
            self._accumulated_content += content_text
            content_block_delta = {
                "type": "content_block_delta",
                "index": text_index,
                "delta": {"type": "text_delta", "text": content_text},
            }
            
            events.append(
                f"event: content_block_delta\n"
                f"data: {json.dumps(content_block_delta, ensure_ascii=False)}\n\n"
            )

        # 处理工具调用增量 - 使用参考项目的逻辑
        if tool_calls:
            # 如果这是第一次遇到工具调用，且 text block 还在开启状态，先关闭它
            if not self._tool_calls and self._content_block_started:
                text_index = 1 if self._thinking_block_sent else 0
                content_block_stop = {"type": "content_block_stop", "index": text_index}
                events.append(
                    f"event: content_block_stop\n"
                    f"data: {json.dumps(content_block_stop, ensure_ascii=False)}\n\n"
                )
                self._content_block_started = False
                logger.debug(f"在第一个工具开始前关闭 text block (index={text_index})")
            
            # 跟踪当前批次中的工具
            current_batch_tools = set()
            
            for tool_call in tool_calls:
                call_id = tool_call.get("id")
                index_delta = tool_call.get("index", 0)
                function = tool_call.get("function", {})

                # 使用 index 作为主要的 key，像参考项目一样
                tool_key = index_delta
                current_batch_tools.add(tool_key)

                # 初始化工具调用信息（如果不存在）
                if tool_key not in self._tool_calls:
                    # 在开始新工具之前，关闭前一个已完成的工具
                    # 找到上一个工具（index 比当前小的最大的）
                    previous_tools = [k for k in self._tool_calls.keys() if k < tool_key]
                    if previous_tools:
                        prev_tool_key = max(previous_tools)
                        prev_tool_info = self._tool_calls[prev_tool_key]
                        # 如果前一个工具已开始但未关闭，且 JSON 已完整，关闭它
                        if (prev_tool_info.get("started") and 
                            not prev_tool_info.get("closed") and
                            prev_tool_info.get("arguments")):
                            try:
                                # 检查 JSON 是否完整
                                json.loads(prev_tool_info["arguments"])
                                # JSON 完整，关闭前一个工具
                                tool_stop = {
                                    "type": "content_block_stop",
                                    "index": prev_tool_info["index"],
                                }
                                events.append(
                                    f"event: content_block_stop\n"
                                    f"data: {json.dumps(tool_stop, ensure_ascii=False)}\n\n"
                                )
                                prev_tool_info["closed"] = True
                                logger.debug(f"在新工具开始前关闭前一个工具 (index={prev_tool_info['index']})")
                            except json.JSONDecodeError:
                                # JSON 未完整，不关闭
                                pass
                    
                    self._content_blocks_count += 1
                    tool_index = self._content_blocks_count

                    self._tool_calls[tool_key] = {
                        "index": tool_index,
                        "id": None,
                        "name": None,
                        "arguments": "",
                        "started": False,
                        "json_sent": False,
                        "last_sent_len": 0,
                        "closed": False,
                    }

                # 获取工具调用信息
                tool_info = self._tool_calls[tool_key]
                tool_index = tool_info["index"]

                # 更新工具 ID（如果提供）
                if call_id:
                    tool_info["id"] = call_id

                # 更新工具名称（如果提供）
                if function.get("name"):
                    tool_info["name"] = function["name"]

                # 累积工具参数
                if function.get("arguments") is not None:
                    arg_fragment = function.get("arguments")
                    if isinstance(arg_fragment, str):
                        # 检查是否是重复发送完整的JSON（而非增量）
                        should_skip = False
                        if arg_fragment and tool_info["arguments"]:
                            # 尝试解析新片段为完整JSON
                            try:
                                parsed_fragment = json.loads(arg_fragment)
                                # 新片段是完整的JSON
                                # 检查当前累积的内容是否也是完整的JSON且内容相同
                                try:
                                    parsed_accumulated = json.loads(tool_info["arguments"])
                                    # 都是完整JSON，比较内容
                                    if parsed_fragment == parsed_accumulated:
                                        # 完全相同，跳过（避免重复）
                                        should_skip = True
                                        logger.debug(f"检测到重复的完整JSON参数，跳过累积")
                                except json.JSONDecodeError:
                                    # 当前累积的不是完整JSON，但新片段是
                                    # 这种情况很可能是已经逐字符累积完成，现在又收到完整的
                                    # 检查内容是否相同
                                    if arg_fragment == tool_info["arguments"]:
                                        should_skip = True
                                        logger.debug(f"检测到重复的完整JSON参数（字符串匹配），跳过累积")
                            except json.JSONDecodeError:
                                # 新片段不是完整JSON，是正常的增量，继续累积
                                pass
                        
                        if not should_skip:
                            tool_info["arguments"] += arg_fragment
                    else:
                        try:
                            tool_info["arguments"] += json.dumps(arg_fragment, ensure_ascii=False)
                        except Exception:
                            tool_info["arguments"] += str(arg_fragment)

                # 只有当我们有完整的工具信息（ID 和名称）且尚未开始时，才发送 content_block_start
                if not tool_info["started"] and tool_info["id"] and tool_info["name"]:
                    tool_info["started"] = True

                    content_block_start = {
                        "type": "content_block_start",
                        "index": tool_index,
                        "content_block": {
                            "type": "tool_use",
                            "id": tool_info["id"],
                            "name": tool_info["name"],
                            "input": {},
                        },
                    }
                    
                    logger.debug(f"  - 工具名: {tool_info['name']}")
                    logger.debug(f"  - 工具ID: {tool_info['id']}")
                    logger.debug(f"  - 索引: {tool_index}")
                    logger.debug(f"  - 完整事件: {json.dumps(content_block_start, ensure_ascii=False)}")
                    
                    tool_start_sse = f"event: content_block_start\ndata: {json.dumps(content_block_start, ensure_ascii=False)}\n\n"
                    events.append(tool_start_sse)
                    
                    # 如果在同一个 chunk 中已经有完整的参数，立即处理
                    # 这解决了单个 chunk 包含完整工具调用的情况
                    if tool_info["arguments"]:
                        # 标记为需要发送参数
                        tool_info["need_send_args"] = True

                # 攒够完整的 JSON 后再发送（避免逐字符增量导致解析困难）
                # 策略：尝试解析 JSON，只有成功后才发送
                if tool_info["started"] and tool_info["arguments"] and not tool_info.get("json_sent"):
                    try:
                        # 尝试解析 JSON 看是否完整
                        json.loads(tool_info["arguments"])
                        # JSON 完整，一次性发送
                        content_block_delta = {
                            "type": "content_block_delta",
                            "index": tool_index,
                            "delta": {
                                "type": "input_json_delta",
                                "partial_json": tool_info["arguments"],
                            },
                        }
                        tool_delta_sse = f"event: content_block_delta\ndata: {json.dumps(content_block_delta, ensure_ascii=False)}\n\n"
                        events.append(tool_delta_sse)
                        tool_info["json_sent"] = True
                        tool_info["last_sent_len"] = len(tool_info["arguments"])
                        logger.debug(f"发送完整工具参数 JSON (index={tool_index}, len={len(tool_info['arguments'])})")
                    except json.JSONDecodeError:
                        # JSON 还不完整，继续等待累积
                        logger.debug(f"工具参数 JSON 尚未完整，继续累积 (index={tool_index}, current_len={len(tool_info['arguments'])})")
                        pass

        # 最后一个chunk: 生成结束事件序列 - 确保只发送一次
        # 注意：即使没有 content_block 或 thinking_block，也需要发送 message_stop（例如只有工具调用的情况）
        if finish_reason and not self._stream_finished:
            self._stream_finished = True  # 标记流已结束，防止重复发送

            # 如果有thinking block但还没关闭，先关闭它
            if self._thinking_block_started and not self._thinking_block_sent:
                thinking_stop = {"type": "content_block_stop", "index": 0}
                events.append(
                    f"event: content_block_stop\n"
                    f"data: {json.dumps(thinking_stop, ensure_ascii=False)}\n\n"
                )
                self._thinking_block_sent = True

            # 文本内容块的 content_block_stop 事件（只有未关闭的才关闭）
            # text block的索引：如果有thinking则是1，否则是0
            text_index = 1 if self._thinking_block_sent else 0
            if self._content_block_started:
                content_block_stop = {"type": "content_block_stop", "index": text_index}
                events.append(
                    f"event: content_block_stop\n"
                    f"data: {json.dumps(content_block_stop, ensure_ascii=False)}\n\n"
                )
                self._content_block_started = False  # 标记为已关闭

            # 工具调用内容块的 content_block_stop 事件（只关闭未关闭的）
            for call_id, tool_info in self._tool_calls.items():
                if tool_info["started"] and not tool_info.get("closed"):
                    tool_stop = {
                        "type": "content_block_stop",
                        "index": tool_info["index"],
                    }
                    events.append(
                        f"event: content_block_stop\n"
                        f"data: {json.dumps(tool_stop, ensure_ascii=False)}\n\n"
                    )
                    tool_info["closed"] = True

            # message_delta事件（包含结束原因和使用统计）
            usage_data = chunk.get("usage") or {}
            
            # 累积 usage 统计（流式响应中每个 chunk 的 usage 可能是增量的）
            if usage_data:
                # prompt_tokens (input_tokens) 通常只在第一个或最后一个 chunk 中出现
                if usage_data.get("prompt_tokens"):
                    self._total_input_tokens = max(self._total_input_tokens, usage_data.get("prompt_tokens", 0))
                
                # completion_tokens (output_tokens) 是累积的
                if usage_data.get("completion_tokens"):
                    self._total_output_tokens = max(self._total_output_tokens, usage_data.get("completion_tokens", 0))
                
                # cached_tokens (cache_read_input_tokens) 通常只在第一个 chunk 中出现
                if usage_data.get("cached_tokens"):
                    self._total_cache_read_tokens = max(self._total_cache_read_tokens, usage_data.get("cached_tokens", 0))
                
                # 也可能在 prompt_tokens_details 中
                prompt_details = usage_data.get("prompt_tokens_details", {})
                if prompt_details and prompt_details.get("cached_tokens"):
                    self._total_cache_read_tokens = max(self._total_cache_read_tokens, prompt_details.get("cached_tokens", 0))

            # 将OpenAI的finish_reason映射到Anthropic的stop_reason
            # OpenAI: stop, length, content_filter, tool_calls
            # Anthropic: end_turn, max_tokens, stop_sequence, tool_use
            if finish_reason == "stop":
                anthropic_stop_reason = "end_turn"
            elif finish_reason == "length":
                anthropic_stop_reason = "max_tokens"
            elif finish_reason == "tool_calls":
                anthropic_stop_reason = "tool_use"
            else:
                anthropic_stop_reason = "end_turn"  # 默认使用end_turn

            # 构建使用统计信息 - 使用累积的值
            if self._total_input_tokens > 0 or self._total_output_tokens > 0:
                usage_info = {
                    "input_tokens": self._total_input_tokens,
                    "output_tokens": self._total_output_tokens,
                    "cache_read_input_tokens": self._total_cache_read_tokens,
                }
            else:
                # 如果没有累积到usage数据，提供基本估算
                estimated_tokens = max(1, len(self._accumulated_content) // 4)
                usage_info = {
                    "input_tokens": 0, 
                    "output_tokens": estimated_tokens,
                    "cache_read_input_tokens": 0,
                }

            # message_delta事件 - 与参考项目格式一致
            message_delta = {
                "type": "message_delta",
                "delta": {
                    "stop_reason": anthropic_stop_reason,
                    "stop_sequence": None,
                },
                "usage": usage_info,
            }
            
            logger.debug(f"  - 停止原因: {anthropic_stop_reason}")
            logger.debug(f"  - 使用统计: {usage_info}")
            logger.debug(f"  - 完整事件: {json.dumps(message_delta, ensure_ascii=False)}")
            
            message_delta_sse = f"event: message_delta\ndata: {json.dumps(message_delta, ensure_ascii=False)}\n\n"
            events.append(message_delta_sse)

            # message_stop事件
            message_stop = {"type": "message_stop"}
            
            logger.debug(f"  - 完整事件: {json.dumps(message_stop, ensure_ascii=False)}")
            
            message_stop_sse = f"event: message_stop\ndata: {json.dumps(message_stop, ensure_ascii=False)}\n\n"
            events.append(message_stop_sse)

        # 直接拼接，因每个事件已包含双换行分隔
        return "".join(events) if events else ""
