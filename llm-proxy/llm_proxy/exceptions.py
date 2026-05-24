"""
统一异常体系
定义LLM Proxy服务中所有自定义异常类
"""

from typing import Dict, Any, Optional


class ProxyException(Exception):
    """基础异常类 - 所有自定义异常的基类"""

    def __init__(
        self,
        message: str,
        error_code: str = "UNKNOWN_ERROR",
        details: Optional[Dict[str, Any]] = None,
    ):
        """
        初始化异常

        Args:
            message: 错误消息
            error_code: 错误代码，用于错误分类和处理
            details: 额外的错误详情字典
        """
        self.message = message
        self.error_code = error_code
        self.details = details or {}
        super().__init__(self.message)

    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式，便于序列化"""
        return {
            "error_code": self.error_code,
            "message": self.message,
            "details": self.details,
            "type": self.__class__.__name__,
        }

    def __str__(self) -> str:
        if self.details:
            return f"[{self.error_code}] {self.message} (details: {self.details})"
        return f"[{self.error_code}] {self.message}"


# ============================================================================
# 服务相关异常
# ============================================================================


class LLMProxyError(ProxyException):
    """LLM代理服务错误"""

    def __init__(
        self,
        message: str,
        provider: Optional[str] = None,
        model: Optional[str] = None,
        status_code: Optional[int] = None,
        **kwargs: Any,
    ):
        details = {}
        if provider:
            details["provider"] = provider
        if model:
            details["model"] = model
        if status_code:
            details["status_code"] = status_code
        details.update(kwargs)
        
        super().__init__(
            message=message,
            error_code="LLM_PROXY_ERROR",
            details=details,
        )


class TaskTimeoutError(ProxyException):
    """任务超时错误"""

    def __init__(
        self,
        message: str,
        task_id: Optional[str] = None,
        timeout_seconds: Optional[float] = None,
        **kwargs: Any,
    ):
        details = {}
        if task_id:
            details["task_id"] = task_id
        if timeout_seconds is not None:
            details["timeout_seconds"] = timeout_seconds
        details.update(kwargs)

        super().__init__(
            message=message,
            error_code="TASK_TIMEOUT",
            details=details,
        )


# ============================================================================
# 验证相关异常
# ============================================================================


class InvalidRequestError(ProxyException):
    """无效的请求"""

    def __init__(
        self,
        message: str,
        request_type: Optional[str] = None,
        **kwargs: Any,
    ):
        details = {}
        if request_type:
            details["request_type"] = request_type
        details.update(kwargs)
        
        super().__init__(
            message=message,
            error_code="INVALID_REQUEST",
            details=details,
        )
