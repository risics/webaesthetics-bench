"""
简化的配置系统

支持单层YAML配置和环境变量覆盖
"""

import os
import yaml
from typing import Dict, Any, Optional
from pathlib import Path
from pydantic import BaseModel, Field
from loguru import logger


class ProviderConfig(BaseModel):
    """LLM Provider配置"""
    
    name: str
    type: str = "openai"  # openai, anthropic
    base_url: str
    api_key: str = ""
    timeout: int = 600
    http_timeout_s: int = 600  # HTTP请求超时时间（秒），兼容旧代码
    rate_limits: Dict[str, int] = Field(default_factory=dict)
    models: list[str] = Field(default_factory=list)
    headers: Dict[str, str] = Field(default_factory=dict)
    provider: Optional[Dict[str, Any]] = None  # OpenRouter等的额外配置


class ServiceConfig(BaseModel):
    """服务配置"""
    
    host: str = "0.0.0.0"
    port: int = 18000
    log_level: str = "INFO"


class ModelsConfig(BaseModel):
    """模型配置"""
    
    mapping: Dict[str, str] = Field(default_factory=dict)
    default: Dict[str, str] = Field(default_factory=lambda: {
        "big_model": "claude-sonnet-3.5",
        "small_model": "claude-haiku-3"
    })


class TraceConfig(BaseModel):
    """轨迹记录配置"""
    
    enabled: bool = True
    directory: str = "./logs/traces"


class ProxyConfig(BaseModel):
    """LLM Proxy完整配置"""
    
    service: ServiceConfig = Field(default_factory=ServiceConfig)
    provider: ProviderConfig
    models: ModelsConfig = Field(default_factory=ModelsConfig)
    trace: TraceConfig = Field(default_factory=TraceConfig)
    
    # 请求限制
    request_timeout_s: int = 3600
    max_tokens_limit: int = 400000
    min_tokens_limit: int = 1
    force_temperature: Optional[float] = None
    force_stream: bool = False

    @property
    def providers(self) -> Dict[str, ProviderConfig]:
        """兼容旧接口：返回provider字典"""
        return {self.provider.name: self.provider}
    
    @property
    def model_mappings(self) -> Dict[str, str]:
        """模型映射"""
        return self.models.mapping
    
    @property
    def default_big_model(self) -> str:
        """默认大模型"""
        return self.models.default.get("big_model", "claude-sonnet-3.5")
    
    @property
    def default_small_model(self) -> str:
        """默认小模型"""
        return self.models.default.get("small_model", "claude-haiku-3")
    
    def get_provider(self, provider_name: str) -> Optional[ProviderConfig]:
        """获取provider配置"""
        if provider_name == self.provider.name or provider_name == self.provider.type:
            return self.provider
        return None
    
    def get_default_provider_format(self) -> str:
        """获取默认provider格式"""
        return self.provider.type
    
    def get_model_mapping(self, source_model: str) -> str:
        """获取模型映射"""
        from llm_proxy.model_manager import ModelMapper
        
        mapper = ModelMapper(
            big_model=self.default_big_model,
            small_model=self.default_small_model,
            custom_mapping=self.model_mappings
        )
        return mapper.map_model(source_model)


def load_config(config_path: Optional[str] = None) -> ProxyConfig:
    """
    加载配置
    
    只从配置文件读取，不使用环境变量覆盖
    配置文件中可以使用 ${ENV_VAR} 语法引用环境变量（主要用于 API 密钥）
    
    Args:
        config_path: 配置文件路径，必须指定
        
    Returns:
        ProxyConfig对象
    """
    # 1. 检查是否指定了配置文件
    if config_path is None:
        raise ValueError("必须指定配置文件路径，例如: --config config/kimi_k2.5.yaml")
    
    # 2. 加载配置文件
    if not Path(config_path).exists():
        raise ValueError(f"配置文件不存在: {config_path}")
    
    logger.debug(f"从配置文件加载: {config_path}")
    with open(config_path, 'r', encoding='utf-8') as f:
        config_data = yaml.safe_load(f) or {}
    
    # 3. 替换配置中的环境变量引用（如 ${API_KEY}）
    config_data = _substitute_env_vars(config_data)
    
    # 4. 验证必需字段
    if "provider" not in config_data or not config_data["provider"]:
        raise ValueError("配置中缺少provider信息")
    
    # 确保provider有name字段
    if "name" not in config_data["provider"]:
        config_data["provider"]["name"] = config_data["provider"].get("type", "default")
    
    # 5. 创建配置对象
    try:
        config = ProxyConfig(**config_data)
        logger.debug(f"配置加载成功: provider={config.provider.name} type={config.provider.type}")
        return config
    except Exception as e:
        logger.exception("配置解析失败")
        raise


def _substitute_env_vars(data: Any) -> Any:
    """递归替换配置中的${VAR}环境变量
    
    只支持 ${VAR_NAME} 格式的环境变量引用
    主要用于 API 密钥等敏感信息
    """
    if isinstance(data, dict):
        return {k: _substitute_env_vars(v) for k, v in data.items()}
    elif isinstance(data, list):
        return [_substitute_env_vars(item) for item in data]
    elif isinstance(data, str):
        # 替换${VAR}格式
        import re
        pattern = r'\$\{([^}]+)\}'
        
        def replace_var(match):
            var_name = match.group(1)
            return os.getenv(var_name, match.group(0))
        
        return re.sub(pattern, replace_var, data)
    else:
        return data


# 全局配置实例
_config: Optional[ProxyConfig] = None


def get_config(config_path: Optional[str] = None) -> ProxyConfig:
    """
    获取全局配置实例
    
    Args:
        config_path: 配置文件路径，必须在首次调用时提供
    """
    global _config
    
    if _config is None:
        # 首次调用时必须提供配置路径
        if config_path is None:
            raise ValueError("首次调用get_config()时必须提供config_path参数")
        _config = load_config(config_path)
    
    return _config


def set_config(config: ProxyConfig):
    """设置全局配置（用于测试）"""
    global _config
    _config = config
