"""
LLM Proxy FastAPI 应用

提供标准的OpenAI和Anthropic兼容API接口
"""

import os
from fastapi import FastAPI, HTTPException, Header, Request
from fastapi.responses import StreamingResponse
from typing import Dict, Any, Optional
from loguru import logger

from llm_proxy.proxy import LLMProxy
from llm_proxy.logger_config import setup_logger
from llm_proxy.config import get_config
from llm_proxy import __version__


def create_app() -> FastAPI:
    """创建FastAPI应用"""
    
    app = FastAPI(
        title="LLM Proxy Service",
        description="统一的LLM API代理服务",
        version=__version__,
    )
    
    # 初始化配置和LLM代理
    config = get_config()
    logger.info(f"初始化LLM Proxy，轨迹目录: {config.trace.directory}")
    
    llm_proxy = LLMProxy(trace_root=config.trace.directory)
    
    @app.get("/")
    async def root():
        """根接口"""
        return {
            "service": "LLM Proxy Service",
            "version": __version__,
            "status": "running",
            "supported_formats": llm_proxy.get_supported_formats(),
            "endpoints": {
                "openai": "/v1/chat/completions",
                "anthropic": "/v1/messages",
                "health": "/health",
                "formats": "/formats",
            },
        }
    
    @app.get("/health")
    async def health_check():
        """健康检查"""
        try:
            health_info = await llm_proxy.health_check()
            return health_info
        except Exception as e:
            logger.exception("健康检查失败")
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.get("/formats")
    async def get_supported_formats():
        """获取支持的格式"""
        return llm_proxy.get_supported_formats()
    
    @app.post("/v1/chat/completions")
    async def openai_chat_completions(
        request_data: Dict[str, Any],
        request: Request,
        task_id: Optional[str] = Header(None, alias="X-Task-ID"),
        trace_id: Optional[str] = Header(None, alias="X-Trace-ID"),
        workspace_dir: Optional[str] = Header(None, alias="X-Workspace-Dir"),
        agent_framework: Optional[str] = Header(None, alias="X-Agent-Framework"),
        agent_version: Optional[str] = Header(None, alias="X-Agent-Version"),
        provider_format: Optional[str] = Header(None, alias="X-Provider-Format"),
    ):
        """OpenAI兼容接口"""
        try:
            # 提取所有请求头
            headers = dict(request.headers)
            
            # 确定provider格式
            if provider_format:
                provider_fmt = provider_format.lower()
            else:
                provider_fmt = config.get_default_provider_format()
            
            logger.debug(f"OpenAI请求: provider={provider_fmt}, model={request_data.get('model')}")
            
            # 处理请求
            if request_data.get("stream", False):
                # 流式响应
                stream = llm_proxy.proxy_streaming_request(
                    agent_format="openai",
                    provider_format=provider_fmt,
                    request_data=request_data,
                    task_id=task_id,
                    trace_id=trace_id,
                    workspace_dir=workspace_dir,
                    agent_framework=agent_framework,
                    agent_version=agent_version,
                    headers=headers,
                )
                
                return StreamingResponse(
                    stream,
                    media_type="text/event-stream",
                    headers={
                        "Cache-Control": "no-cache",
                        "Connection": "keep-alive",
                        "Access-Control-Allow-Origin": "*",
                    },
                )
            else:
                # 非流式响应
                response = await llm_proxy.proxy_request(
                    agent_format="openai",
                    provider_format=provider_fmt,
                    request_data=request_data,
                    task_id=task_id,
                    trace_id=trace_id,
                    workspace_dir=workspace_dir,
                    agent_framework=agent_framework,
                    agent_version=agent_version,
                    headers=headers,
                )
                
                return response
        
        except Exception as e:
            logger.exception("OpenAI接口错误")
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.post("/v1/messages")
    async def anthropic_messages(
        request_data: Dict[str, Any],
        request: Request,
        task_id: Optional[str] = Header(None, alias="X-Task-ID"),
        trace_id: Optional[str] = Header(None, alias="X-Trace-ID"),
        workspace_dir: Optional[str] = Header(None, alias="X-Workspace-Dir"),
        agent_framework: Optional[str] = Header(None, alias="X-Agent-Framework"),
        agent_version: Optional[str] = Header(None, alias="X-Agent-Version"),
        provider_format: Optional[str] = Header(None, alias="X-Provider-Format"),
    ):
        """Anthropic兼容接口"""
        try:
            # 提取所有请求头
            headers = dict(request.headers)
            
            # 确定provider格式
            if provider_format:
                provider_fmt = provider_format.lower()
            else:
                # Anthropic端点优先使用anthropic provider
                provider_fmt = "anthropic" if config.get_provider("anthropic") else config.get_default_provider_format()
            
            logger.debug(f"Anthropic请求: provider={provider_fmt}, model={request_data.get('model')}")
            
            # 处理请求
            if request_data.get("stream", False):
                # 流式响应
                stream = llm_proxy.proxy_streaming_request(
                    agent_format="anthropic",
                    provider_format=provider_fmt,
                    request_data=request_data,
                    task_id=task_id,
                    trace_id=trace_id,
                    workspace_dir=workspace_dir,
                    agent_framework=agent_framework,
                    agent_version=agent_version,
                    headers=headers,
                )
                
                return StreamingResponse(
                    stream,
                    media_type="text/event-stream",
                    headers={
                        "Cache-Control": "no-cache",
                        "Connection": "keep-alive",
                        "Access-Control-Allow-Origin": "*",
                    },
                )
            else:
                # 非流式响应
                response = await llm_proxy.proxy_request(
                    agent_format="anthropic",
                    provider_format=provider_fmt,
                    request_data=request_data,
                    task_id=task_id,
                    trace_id=trace_id,
                    workspace_dir=workspace_dir,
                    agent_framework=agent_framework,
                    agent_version=agent_version,
                    headers=headers,
                )
                
                return response
        
        except Exception as e:
            logger.exception("Anthropic接口错误")
            raise HTTPException(status_code=500, detail=str(e))
    
    return app


# 延迟创建应用实例（避免在导入时就需要配置）
app = None

def get_app():
    """获取或创建应用实例"""
    global app
    if app is None:
        app = create_app()
    return app


if __name__ == "__main__":
    import sys
    import uvicorn
    
    # 配置日志级别（从环境变量读取，默认INFO）
    log_level = os.getenv("LLM_PROXY_LOG_LEVEL", "INFO")
    setup_logger(log_level)
    
    # 从环境变量或命令行参数获取配置文件路径
    config_path = None
    if len(sys.argv) > 1 and sys.argv[1].endswith('.yaml'):
        config_path = sys.argv[1]
    elif os.getenv("LLM_PROXY_CONFIG"):
        config_path = os.getenv("LLM_PROXY_CONFIG")
    
    if config_path is None:
        logger.error("必须通过环境变量LLM_PROXY_CONFIG或命令行参数指定配置文件")
        logger.error("示例: export LLM_PROXY_CONFIG=config/kimi_k2.5.yaml && python -m llm_proxy.app")
        logger.error("或者: python -m llm_proxy.app config/kimi_k2.5.yaml")
        sys.exit(1)
    
    config = get_config(config_path)
    
    # 设置跳过代理的环境变量（可选）
    os.environ.setdefault("NO_PROXY", "*")
    
    logger.info(f"启动服务: {config.service.host}:{config.service.port}")
    
    uvicorn.run(
        "llm_proxy.app:get_app",
        factory=True,
        host=config.service.host,
        port=config.service.port,
        log_level=config.service.log_level.lower(),
    )

