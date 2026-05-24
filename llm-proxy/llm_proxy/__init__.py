"""
LLM Proxy - 统一的LLM API代理服务

提供统一的接口来代理不同的LLM Provider（OpenAI、Anthropic等），
支持多种Agent框架格式转换，提供轨迹记录和模型映射功能。
"""

__version__ = "0.0.1"
__author__ = "Anonymous"

from llm_proxy.proxy import LLMProxy
from llm_proxy.config import ProxyConfig, load_config

__all__ = ["LLMProxy", "ProxyConfig", "load_config"]
