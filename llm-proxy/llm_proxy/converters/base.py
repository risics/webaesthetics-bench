"""
格式转换器基类
定义统一的转换接口
"""

from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseConverter(ABC):
    """格式转换器基类"""

    @abstractmethod
    def from_agent_format(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """从Agent格式转换为标准格式"""
        pass

    @abstractmethod
    def to_agent_format(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """从标准格式转换为Agent格式"""
        pass

    @abstractmethod
    def to_provider_format(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """从标准格式转换为Provider格式"""
        pass

    @abstractmethod
    def from_provider_format(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """从Provider格式转换为标准格式"""
        pass

    def from_provider_stream_chunk(self, chunk: Dict[str, Any]) -> Dict[str, Any]:
        """从Provider流式响应块转换为标准格式（可选实现）"""
        return chunk

    def to_agent_stream_chunk(self, chunk: Dict[str, Any]) -> str:
        """从标准格式转换为Agent流式响应块（可选实现）"""
        return chunk
