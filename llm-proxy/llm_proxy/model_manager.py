"""
模型管理器
负责模型映射的统一管理
"""

from typing import Dict, Any, Optional
from loguru import logger


class ModelMapper:
    """
    模型映射器 - 统一的模型映射逻辑
    
    映射规则：
    - claude-sonnet-4-5-20250929 -> big_model
    - claude-sonnet-4-20250514 -> big_model
    - claude-opus-4-1-20250805 -> big_model
    - claude-haiku-4-5-20251001 -> small_model
    - claude-3-5-haiku-20241022 -> small_model
    """
    
    # 映射到 big_model 的模型列表
    BIG_MODEL_LIST = [
        "claude-sonnet-4-5-20250929",
        "claude-sonnet-4-20250514",
        "claude-opus-4-1-20250805",
    ]
    
    # 映射到 small_model 的模型列表
    SMALL_MODEL_LIST = [
        "claude-haiku-4-5-20251001",
        "claude-3-5-haiku-20241022",
    ]
    
    def __init__(
        self,
        big_model: str,
        small_model: str,
        custom_mapping: Optional[Dict[str, str]] = None
    ):
        """
        初始化模型映射器
        
        Args:
            big_model: 大模型名称
            small_model: 小模型名称
            custom_mapping: 自定义映射规则（可选）
        """
        self.big_model = big_model
        self.small_model = small_model
        self.custom_mapping = custom_mapping or {}
        
        logger.debug(
            "模型映射器初始化",
            big_model=big_model,
            small_model=small_model,
            custom_mappings=len(self.custom_mapping)
        )
    
    def map_model(self, source_model: str) -> str:
        """
        执行模型映射
        
        Args:
            source_model: 源模型名称
            
        Returns:
            映射后的模型名称
        """
        if not source_model:
            logger.warning("模型名称为空，使用默认大模型")
            return self.big_model
        
        # 1. 优先使用自定义映射（如果配置了）
        if self.custom_mapping:
            # 直接映射
            if source_model in self.custom_mapping:
                mapped = self.custom_mapping[source_model]
                logger.debug(f"自定义映射: {source_model} -> {mapped}")
                return mapped
            
            # 模糊匹配
            source_model_lower = source_model.lower()
            for key, value in self.custom_mapping.items():
                if key.lower() in source_model_lower:
                    logger.debug(f"自定义模糊映射: {source_model} -> {value}")
                    return value
        
        # 2. 使用代码层面的映射规则
        # 精确匹配 big_model
        if source_model in self.BIG_MODEL_LIST:
            logger.debug(f"映射到big_model: {source_model} -> {self.big_model}")
            return self.big_model
        
        # 精确匹配 small_model
        if source_model in self.SMALL_MODEL_LIST:
            logger.debug(f"映射到small_model: {source_model} -> {self.small_model}")
            return self.small_model
        
        # 3. 默认映射规则（根据模型名称中的关键词）
        source_model_lower = source_model.lower()
        if "haiku" in source_model_lower:
            logger.debug(f"使用haiku默认映射: {source_model} -> {self.small_model}")
            return self.small_model
        else:
            logger.debug(f"使用默认大模型映射: {source_model} -> {self.big_model}")
            return self.big_model
    
    def get_mapping_info(self) -> Dict[str, Any]:
        """获取模型映射信息"""
        return {
            "big_model": self.big_model,
            "small_model": self.small_model,
            "custom_mappings": self.custom_mapping,
            "big_model_list": self.BIG_MODEL_LIST,
            "small_model_list": self.SMALL_MODEL_LIST,
        }
