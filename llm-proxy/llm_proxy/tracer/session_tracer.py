"""
基于 Session 的轨迹记录器

按照 agent_framework 和 session 组织轨迹文件，并根据模型类型分别存储
轨迹路径格式: logs/{agent_framework}/YYYYMMDD_HHMMSS_session_{session_id}/{model_type}.jsonl
其中 model_type 为 big_model 或 small_model
"""

import json
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, Optional
from loguru import logger

from llm_proxy.tracer.utils import (
    extract_client_info,
    extract_session_info,
    sanitize_session_id,
)


class SessionTracer:
    """基于 Session 的轨迹记录器"""
    
    def __init__(self, base_dir: str = "./logs"):
        """
        初始化 SessionTracer
        
        Args:
            base_dir: 日志根目录
        """
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)
        
        # 缓存：session -> file handle
        self._log_files = {}
        
        # 会话信息缓存：request_id -> session_info (支持并发请求)
        self._request_sessions = {}
        
        # session目录创建时间缓存：用于为每个session目录添加时间戳前缀
        self._session_dir_timestamps = {}
    
    def _get_log_path(
        self,
        agent_framework: str,
        session_id: str,
        model_type: str = "big_model",
    ) -> Path:
        """
        获取日志文件路径
        
        Args:
            agent_framework: 客户端框架名称
            session_id: 会话ID
            model_type: 模型类型 (big_model 或 small_model)
            
        Returns:
            日志文件路径
        """
        # 清理文件名
        safe_framework = agent_framework.replace('/', '-').replace(' ', '_')
        safe_session = sanitize_session_id(session_id)
        
        # 为session目录生成或获取时间戳前缀
        session_key = f"{safe_framework}:{safe_session}"
        if session_key not in self._session_dir_timestamps:
            self._session_dir_timestamps[session_key] = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        session_timestamp = self._session_dir_timestamps[session_key]
        
        # 构建路径: logs/{framework}/{timestamp}_session_{session_id}/
        session_dir = self.base_dir / safe_framework / f"{session_timestamp}_session_{safe_session}"
        session_dir.mkdir(parents=True, exist_ok=True)
        
        # 文件名: {model_type}.jsonl (big_model.jsonl 或 small_model.jsonl)
        log_file = session_dir / f"{model_type}.jsonl"
        
        return log_file
    
    def _get_or_create_log_file(
        self,
        agent_framework: str,
        session_id: str,
        model_type: str = "big_model",
    ) -> Path:
        """
        获取或创建日志文件
        
        Args:
            agent_framework: 客户端框架名称
            session_id: 会话ID
            model_type: 模型类型 (big_model 或 small_model)
            
        Returns:
            日志文件路径
        """
        cache_key = f"{agent_framework}:{session_id}:{model_type}"
        
        if cache_key not in self._log_files:
            log_path = self._get_log_path(agent_framework, session_id, model_type)
            self._log_files[cache_key] = log_path
            
            logger.debug(f"创建新的会话日志文件 framework={agent_framework} session_id={session_id[:8]} model_type={model_type} path={str(log_path)}")
        
        return self._log_files[cache_key]
    
    def _determine_model_type(self, model_name: Optional[str]) -> str:
        """
        根据模型名称判断模型类型
        
        Args:
            model_name: 模型名称
            
        Returns:
            模型类型: "big_model" 或 "small_model"
        """
        if not model_name:
            return "big_model"
        
        model_lower = model_name.lower()
        
        # 根据模型名称中的关键词判断
        # small_model 关键词：haiku
        if "haiku" in model_lower:
            return "small_model"
        
        # 默认为 big_model
        return "big_model"
    
    async def record_agent_request(
        self,
        request_id: str,
        agent_format: str,
        raw_request: Dict[str, Any],
        timestamp: datetime,
        task_id: Optional[str] = None,
        trace_id: Optional[str] = None,
        workspace_dir: Optional[str] = None,
        headers: Optional[Dict[str, str]] = None,
        **extra_fields
    ) -> Dict[str, str]:
        """
        记录Agent请求
        
        Args:
            request_id: 请求ID
            agent_format: Agent格式 (openai, anthropic等)
            raw_request: 原始请求数据
            timestamp: 时间戳
            task_id: 任务ID
            trace_id: 轨迹ID
            workspace_dir: 工作目录
            headers: HTTP headers
            **extra_fields: 额外字段
            
        Returns:
            包含客户端和会话信息的字典
        """
        # 提取客户端和会话信息
        headers = headers or {}
        client_info = extract_client_info(headers)
        session_info = extract_session_info(headers, raw_request)
        
        # 确定 agent_framework (优先使用提取的，否则使用agent_format)
        agent_framework = client_info.get("agent_framework") or agent_format
        session_id = session_info.get("session_id") or request_id[:8]
        
        # 从请求中提取模型名称并判断模型类型
        model = raw_request.get("model", "")
        model_type = self._determine_model_type(model)
        
        # 构建日志记录
        log_record = {
            "type": "agent_request",
            "request_id": request_id,
            "task_id": task_id,
            "trace_id": trace_id,
            "timestamp": timestamp.isoformat(),
            "agent_format": agent_format,
            "agent_framework": agent_framework,
            "agent_version": client_info.get("agent_version"),
            "client_type": client_info.get("client_type"),
            "session_id": session_info.get("session_id"),
            "user_id": session_info.get("user_id"),
            "account_id": session_info.get("account_id"),
            "workspace_dir": workspace_dir,
            "model": model,
            "model_type": model_type,
            "raw_request": raw_request,
            "headers": self._sanitize_headers(headers),
        }
        
        # 添加额外字段（只添加非None的值，避免覆盖已提取的信息）
        for key, value in extra_fields.items():
            if value is not None:
                log_record[key] = value
        
        # 写入日志（根据模型类型选择文件）
        log_path = self._get_or_create_log_file(agent_framework, session_id, model_type)
        self._write_log(log_path, log_record)
        
        # 缓存session信息供后续使用（使用request_id作为key，支持并发请求）
        self._request_sessions[request_id] = {
            "agent_framework": agent_framework,
            "session_id": session_id,
            "model_type": model_type,
        }
        
        return {
            "agent_framework": agent_framework,
            "session_id": session_id,
            "model_type": model_type,
            "log_path": str(log_path),
        }
    
    async def record_proxy_provider_request(
        self,
        request_id: str,
        provider_format: str,
        raw_request: Dict[str, Any],
        timestamp: datetime,
        task_id: Optional[str] = None,
        trace_id: Optional[str] = None,
        **extra_fields
    ):
        """记录发送给provider的请求"""
        # 使用request_id获取对应的session信息
        session_info = self._request_sessions.get(request_id, {})
        agent_framework = session_info.get("agent_framework", "unknown")
        session_id = session_info.get("session_id", request_id[:8])
        model_type = session_info.get("model_type", "big_model")
        
        log_record = {
            "type": "proxy_provider_request",
            "request_id": request_id,
            "task_id": task_id,
            "trace_id": trace_id,
            "timestamp": timestamp.isoformat(),
            "provider_format": provider_format,
            "raw_request": raw_request,
        }
        log_record.update(extra_fields)
        
        log_path = self._get_or_create_log_file(agent_framework, session_id, model_type)
        self._write_log(log_path, log_record)
    
    async def record_proxy_provider_response(
        self,
        request_id: str,
        raw_response: Dict[str, Any],
        timestamp: datetime,
        task_id: Optional[str] = None,
        trace_id: Optional[str] = None,
        provider_format: Optional[str] = None,
        **extra_fields
    ):
        """记录provider的响应"""
        # 使用request_id获取对应的session信息
        session_info = self._request_sessions.get(request_id, {})
        agent_framework = session_info.get("agent_framework", "unknown")
        session_id = session_info.get("session_id", request_id[:8])
        model_type = session_info.get("model_type", "big_model")
        
        log_record = {
            "type": "proxy_provider_response",
            "request_id": request_id,
            "task_id": task_id,
            "trace_id": trace_id,
            "timestamp": timestamp.isoformat(),
            "raw_response": raw_response,
        }
        if provider_format:
            log_record["provider_format"] = provider_format
        log_record.update(extra_fields)
        
        log_path = self._get_or_create_log_file(agent_framework, session_id, model_type)
        self._write_log(log_path, log_record)
    
    async def record_agent_response(
        self,
        request_id: str,
        raw_response: Dict[str, Any],
        timestamp: datetime,
        task_id: Optional[str] = None,
        trace_id: Optional[str] = None,
        agent_format: Optional[str] = None,
        **extra_fields
    ):
        """记录返回给agent的响应"""
        # 使用request_id获取对应的session信息
        session_info = self._request_sessions.get(request_id, {})
        agent_framework = session_info.get("agent_framework", "unknown")
        session_id = session_info.get("session_id", request_id[:8])
        model_type = session_info.get("model_type", "big_model")
        
        log_record = {
            "type": "agent_response",
            "request_id": request_id,
            "task_id": task_id,
            "trace_id": trace_id,
            "timestamp": timestamp.isoformat(),
            "raw_response": raw_response,
        }
        if agent_format:
            log_record["agent_format"] = agent_format
        log_record.update(extra_fields)
        
        log_path = self._get_or_create_log_file(agent_framework, session_id, model_type)
        self._write_log(log_path, log_record)
        
        # 请求处理完成，清理缓存（避免内存泄漏）
        self._request_sessions.pop(request_id, None)
    
    async def record_llm_error(
        self,
        request_id: str,
        error: str,
        timestamp: datetime,
        task_id: Optional[str] = None,
        trace_id: Optional[str] = None,
        duration: Optional[float] = None,
        context: Optional[Dict[str, Any]] = None,
        **extra_fields
    ):
        """记录错误"""
        # 使用request_id获取对应的session信息
        session_info = self._request_sessions.get(request_id, {})
        agent_framework = session_info.get("agent_framework", "unknown")
        session_id = session_info.get("session_id", request_id[:8])
        model_type = session_info.get("model_type", "big_model")
        
        log_record = {
            "type": "error",
            "request_id": request_id,
            "task_id": task_id,
            "trace_id": trace_id,
            "timestamp": timestamp.isoformat(),
            "error": error,
            "duration": duration,
            "context": context,
        }
        log_record.update(extra_fields)
        
        log_path = self._get_or_create_log_file(agent_framework, session_id, model_type)
        self._write_log(log_path, log_record)
        
        # 错误发生时也清理缓存
        self._request_sessions.pop(request_id, None)
    
    def _sanitize_headers(self, headers: Dict[str, str]) -> Dict[str, str]:
        """
        脱敏headers中的敏感信息
        
        Args:
            headers: 原始headers
            
        Returns:
            脱敏后的headers
        """
        sanitized = {}
        sensitive_keys = ["authorization", "x-api-key", "api-key", "cookie"]
        
        for key, value in headers.items():
            if key.lower() in sensitive_keys:
                # 只保留最后4位
                sanitized[key] = "***" + value[-4:] if len(value) > 4 else "***"
            else:
                sanitized[key] = value
        
        return sanitized
    
    def _write_log(self, log_path: Path, record: Dict[str, Any]):
        """
        写入日志记录
        
        Args:
            log_path: 日志文件路径
            record: 日志记录
        """
        try:
            with open(log_path, 'a', encoding='utf-8') as f:
                json.dump(record, f, ensure_ascii=False)
                f.write('\n')
        except Exception as e:
            logger.error(f"写入日志失败 path={str(log_path)} error={e}")
    
    def close(self):
        """关闭所有打开的日志文件"""
        self._log_files.clear()

