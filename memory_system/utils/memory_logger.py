#!/usr/bin/env python3
"""
记忆系统日志管理器 - Memory System Logger
统一日志格式和级别，支持轮转
"""

import logging
import logging.handlers
from pathlib import Path
from datetime import datetime

WORKSPACE = Path.home() / "projects/brain-tumor-segmentation"
LOG_DIR = WORKSPACE / "memory/logs"


class MemoryLogger:
    """记忆系统日志管理器"""
    
    _loggers = {}
    
    @classmethod
    def get_logger(cls, name: str, log_file: str = None) -> logging.Logger:
        """
        获取或创建日志记录器
        
        Args:
            name: 日志器名称 (如 'autonomous', 'nightly_review')
            log_file: 日志文件名 (可选，默认使用 name.log)
        
        Returns:
            logging.Logger 实例
        """
        if name in cls._loggers:
            return cls._loggers[name]
        
        # 创建日志器
        logger = logging.getLogger(f"memory_system.{name}")
        logger.setLevel(logging.INFO)
        
        # 避免重复处理器
        if logger.handlers:
            return logger
        
        # 确保日志目录存在
        LOG_DIR.mkdir(parents=True, exist_ok=True)
        
        # 文件处理器 (轮转)
        log_path = LOG_DIR / (log_file or f"{name}.log")
        file_handler = logging.handlers.RotatingFileHandler(
            log_path,
            maxBytes=10 * 1024 * 1024,  # 10MB
            backupCount=5,
            encoding='utf-8'
        )
        file_handler.setLevel(logging.INFO)
        
        # 控制台处理器
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.WARNING)  # 控制台只显示警告及以上
        
        # 格式化器
        formatter = logging.Formatter(
            '[%(asctime)s] [%(name)s] [%(levelname)s] %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        # 添加处理器
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
        cls._loggers[name] = logger
        return logger
    
    @classmethod
    def log_event(cls, module: str, event: str, details: str = "", level: str = "info"):
        """
        记录事件的便捷方法
        
        Args:
            module: 模块名
            event: 事件类型
            details: 详细信息
            level: 日志级别 (debug/info/warning/error/critical)
        """
        logger = cls.get_logger(module)
        message = f"[{event}] {details}"
        
        level_map = {
            "debug": logger.debug,
            "info": logger.info,
            "warning": logger.warning,
            "error": logger.error,
            "critical": logger.critical
        }
        
        log_func = level_map.get(level.lower(), logger.info)
        log_func(message)


# 便捷函数
def get_logger(name: str):
    """获取日志器的便捷函数"""
    return MemoryLogger.get_logger(name)


def log(module: str, event: str, details: str = "", level: str = "info"):
    """记录事件的便捷函数"""
    MemoryLogger.log_event(module, event, details, level)


if __name__ == "__main__":
    # 测试
    logger = get_logger("test")
    logger.info("测试日志消息")
    
    log("autonomous", "key_info_extracted", "记住我喜欢Python", "info")
    log("nightly_review", "duplicate_found", "发现2组重复记忆", "warning")
    
    print(f"日志文件位置: {LOG_DIR}")
