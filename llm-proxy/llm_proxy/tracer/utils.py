"""
日志记录工具函数

从请求中提取客户端信息和会话信息
"""

import re
from typing import Dict, Optional, Tuple


def extract_client_info(headers: Dict[str, str]) -> Dict[str, Optional[str]]:
    """
    从 headers 中提取客户端信息
    
    Args:
        headers: HTTP 请求头
        
    Returns:
        包含客户端信息的字典:
        - agent_framework: 客户端框架 (claude-cli, openai-sdk, curl等)
        - agent_version: 客户端版本
        - client_type: 客户端类型 (cli, sdk, browser等)
    """
    # 不区分大小写查找headers
    def get_header(key: str) -> str:
        for k, v in headers.items():
            if k.lower() == key.lower():
                return v
        return ""
    
    user_agent = get_header("user-agent")
    x_app = get_header("x-app")
    
    info = {
        "agent_framework": None,
        "agent_version": None,
        "client_type": None,
    }
    
    # 从 user-agent 解析客户端信息
    # 示例: "claude-cli/2.0.31 (external, cli)"
    if "claude-cli" in user_agent.lower():
        match = re.search(r"claude-cli/(\S+)", user_agent)
        if match:
            info["agent_framework"] = "claude-cli"
            info["agent_version"] = match.group(1)
            info["client_type"] = "cli"
    
    # OpenAI SDK
    elif "openai-python" in user_agent.lower():
        match = re.search(r"openai-python/(\S+)", user_agent)
        if match:
            info["agent_framework"] = "openai-python"
            info["agent_version"] = match.group(1)
            info["client_type"] = "sdk"
    # curl
    elif "curl" in user_agent.lower():
        info["agent_framework"] = "curl"
        match = re.search(r"curl/(\S+)", user_agent)
        if match:
            info["agent_version"] = match.group(1)
        info["client_type"] = "cli"
    
    # 通用情况
    else:
        # 尝试从第一个词提取
        parts = user_agent.split()
        if parts:
            info["agent_framework"] = parts[0].split('/')[0]
    
    # 从 x-app header 补充信息
    if x_app:
        info["client_type"] = x_app
    
    return info


def extract_session_info(
    headers: Dict[str, str],
    raw_data: Optional[Dict] = None
) -> Dict[str, Optional[str]]:
    """
    从 headers 和请求数据中提取会话信息
    
    Args:
        headers: HTTP 请求头
        raw_data: 请求数据（可能包含 metadata.user_id）
        
    Returns:
        包含会话信息的字典:
        - session_id: 会话ID
        - user_id: 用户ID
        - account_id: 账户ID
    """
    # 不区分大小写查找headers
    def get_header(key: str) -> Optional[str]:
        for k, v in headers.items():
            if k.lower() == key.lower():
                return v
        return None
    
    info = {
        "session_id": None,
        "user_id": None,
        "account_id": None,
    }
    
    # 从 metadata.user_id 提取
    # 格式: "user_<hash>_account_<account>_session_<session>"
    if raw_data and "metadata" in raw_data:
        user_id_str = raw_data["metadata"].get("user_id", "")
        
        if user_id_str:
            info["user_id"] = user_id_str
            
            # 提取 session_id
            session_match = re.search(r"session_([a-zA-Z0-9\-_]+)", user_id_str)
            if session_match:
                info["session_id"] = session_match.group(1)
            
            # 提取 account (如果有)
            # 修正正则：account后面跟的内容可能是session而不是_
            account_match = re.search(r"account_([a-zA-Z0-9_\-]+?)_session", user_id_str)
            if account_match:
                info["account_id"] = account_match.group(1)
    
    # 从 headers 提取 (备用)
    if not info["session_id"]:
        # 尝试从常见的 session header 中提取
        session_headers = [
            "x-session-id",
            "x-trace-id",
            "x-task-id",
            "sentry-trace",
        ]
        for header_key in session_headers:
            value = get_header(header_key)
            if value:
                # 提取 UUID 格式的 ID
                match = re.search(r"([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})", value)
                if match:
                    info["session_id"] = match.group(1)
                    break
    
    return info


def sanitize_session_id(session_id: str) -> str:
    """
    清理 session_id，使其适合作为文件名
    
    Args:
        session_id: 原始 session ID
        
    Returns:
        清理后的 session ID
    """
    # 移除不安全的文件名字符
    safe_id = re.sub(r'[^\w\-]', '_', session_id)
    # 限制长度
    if len(safe_id) > 64:
        safe_id = safe_id[:64]
    return safe_id

