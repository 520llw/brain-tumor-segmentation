#!/usr/bin/env python3
"""
记忆系统配置管理器 - Memory System Config Manager
统一管理所有配置，支持热加载
"""

import json
from pathlib import Path
from typing import Dict, Any

WORKSPACE = Path.home() / "projects/brain-tumor-segmentation"
CONFIG_FILE = WORKSPACE / "config/memory_config.json"


class ConfigManager:
    """配置管理器 - 单例模式"""
    
    _instance = None
    _config = {}
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        if not cls._config:  # 如果配置为空，加载
            cls._load_config()
        return cls._instance
    
    @classmethod
    def _load_config(cls):
        """加载配置"""
        if CONFIG_FILE.exists():
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                cls._config = json.load(f)
        else:
            cls._config = cls._get_default_config()
            cls._save_config()
    
    @classmethod
    def _get_default_config(cls) -> Dict[str, Any]:
        """获取默认配置"""
        return {
            "version": "3.0",
            "autonomous": {
                "ambiguity_threshold": 3,
                "strong_signals": [
                    r'记住[：:](.+?)(?=\n|$|。|！)',
                    r'以后|下次|以后每次(.+?)(?=\n|$|。|！)',
                    r'我(是|喜欢|偏好|讨厌|不用|总是|从不)(.+?)(?=\n|$|。|！)',
                    r'重要|关键|必须|一定(.+?)(?=\n|$|。|！)',
                ],
                "auto_save_enabled": True,
                "notification_enabled": True
            },
            "satisfaction": {
                "long_conversation_threshold": 20,
                "periodic_check_interval": 1800,  # 30分钟
                "task_cooldown": 300,  # 5分钟
                "negative_signals": [
                    r'不太对', r'好像有问题', r'不对', r'错了',
                    r'不行', r'不好', r'没用', r'没理解',
                    r'不是我要的', r'偏离了', r'跑题了'
                ]
            },
            "nightly_review": {
                "auto_trigger": True,
                "merge_duplicates": True,
                "promote_threshold": 0.8,
                "max_gaps_to_track": 5
            },
            "self_review": {
                "quality_threshold": 7,  # 7分以上算合格
                "slow_task_threshold": 300,  # 5分钟算慢
                "auto_review_enabled": True
            },
            "logging": {
                "level": "INFO",
                "max_file_size": 10 * 1024 * 1024,  # 10MB
                "backup_count": 5
            }
        }
    
    @classmethod
    def _save_config(cls):
        """保存配置"""
        CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(cls._config, f, ensure_ascii=False, indent=2)
    
    @classmethod
    def get(cls, key: str, default=None):
        """获取配置项"""
        keys = key.split('.')
        value = cls._config
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        return value
    
    @classmethod
    def set(cls, key: str, value: Any):
        """设置配置项"""
        keys = key.split('.')
        config = cls._config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value
        cls._save_config()
    
    @classmethod
    def reload(cls):
        """重新加载配置"""
        cls._load_config()
    
    @classmethod
    def get_all(cls) -> Dict:
        """获取全部配置"""
        return cls._config.copy()


# 便捷函数
def config(key: str, default=None):
    """获取配置的便捷函数"""
    return ConfigManager.get(key, default)


def set_config(key: str, value: Any):
    """设置配置的便捷函数"""
    ConfigManager.set(key, value)


if __name__ == "__main__":
    # 测试
    print("默认配置:")
    print(json.dumps(ConfigManager.get_all(), indent=2, ensure_ascii=False))
    
    print("\n获取嵌套配置:")
    print(f"ambiguity_threshold: {config('autonomous.ambiguity_threshold')}")
    
    print("\n设置配置:")
    set_config("autonomous.test_value", 100)
    print(f"test_value: {config('autonomous.test_value')}")
