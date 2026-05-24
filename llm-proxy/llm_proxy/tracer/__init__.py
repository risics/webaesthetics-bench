"""
LLM Proxy 轨迹记录模块

提供智能的轨迹记录功能，支持：
- 按 agent_framework 和 session 组织日志
- 从请求中提取客户端信息
- 完整的请求/响应链路记录
"""

from llm_proxy.tracer.session_tracer import SessionTracer
from llm_proxy.tracer.utils import extract_session_info, extract_client_info

__all__ = [
    "SessionTracer",
    "extract_session_info",
    "extract_client_info",
]
