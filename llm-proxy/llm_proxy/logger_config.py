"""日志配置模块

根据 Loguru 官方文档，logger 是开箱即用的，已经预配置输出到 stderr。
我们只需要移除默认handler并添加自定义的即可。
参考: https://loguru.readthedocs.io/en/stable/overview.html
"""

import sys
from loguru import logger


def setup_logger(level: str = "INFO"):
    """配置 Loguru 日志级别
    
    Loguru 默认已经配置好了输出到 stderr，我们只需要调整级别和格式。
    
    Args:
        level: 日志级别 (DEBUG, INFO, WARNING, ERROR)
    """
    # 移除默认 handler（ID通常是0）
    logger.remove()
    
    # 添加自定义 handler
    logger.add(
        sys.stderr,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <level>{message}</level>",
        level=level.upper(),
        colorize=True,
        backtrace=True,
        diagnose=False,
    )
