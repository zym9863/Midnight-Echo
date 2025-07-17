"""
应用配置文件
Application Configuration
"""

import os
from pathlib import Path

# 应用基本信息
APP_NAME = "午夜回响 Midnight Echo"
APP_VERSION = "0.1.0"
APP_DESCRIPTION = "情感树洞与疗愈路径生成器"

# 路径配置
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
MEMORY_FILE = DATA_DIR / "memories.json"

# 确保数据目录存在
DATA_DIR.mkdir(exist_ok=True)

# Streamlit配置
STREAMLIT_CONFIG = {
    "page_title": APP_NAME,
    "page_icon": "🌙",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# 情感分析配置
EMOTION_CONFIG = {
    "default_language": "zh",
    "sentiment_threshold": 0.1,
    "emotion_categories": [
        "happy", "sad", "angry", "anxious", 
        "lonely", "tired", "confused", "neutral"
    ]
}

# 音乐推荐配置
MUSIC_CONFIG = {
    "default_recommendations": 3,
    "max_playlist_size": 10,
    "supported_platforms": [
        "youtube", "spotify", "apple_music", "netease"
    ]
}

# 疗愈路径配置
HEALING_CONFIG = {
    "default_duration": 10,  # 分钟
    "healing_types": [
        "deep_healing", "comfort", "calming", 
        "energizing", "clarity", "general"
    ],
    "intensity_levels": ["low", "medium", "high"]
}

# 视觉效果配置
VISUAL_CONFIG = {
    "animation_duration": 2000,  # 毫秒
    "particle_count": 20,
    "color_themes": {
        "seal": ["#4A90E2", "#357ABD", "#2E5C8A"],
        "release": ["#FFD700", "#FFA500", "#FF6347"],
        "destroy": ["#FF4444", "#CC0000", "#990000"],
        "store": ["#4CAF50", "#45A049", "#3D8B40"]
    }
}

# 数据存储配置
STORAGE_CONFIG = {
    "memory_file": str(MEMORY_FILE),
    "backup_enabled": True,
    "backup_interval": 24,  # 小时
    "max_memories": 1000,
    "auto_cleanup": True
}

# 隐私配置
PRIVACY_CONFIG = {
    "local_storage_only": True,
    "no_external_requests": True,
    "data_encryption": False,  # 可以在未来版本中启用
    "anonymous_usage": True
}

# 日志配置
LOGGING_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "file_enabled": False,
    "console_enabled": True
}

# 开发配置
DEV_CONFIG = {
    "debug_mode": False,
    "test_data_enabled": False,
    "performance_monitoring": False
}

# 获取配置函数
def get_config(section: str = None):
    """获取配置"""
    configs = {
        "app": {
            "name": APP_NAME,
            "version": APP_VERSION,
            "description": APP_DESCRIPTION
        },
        "paths": {
            "base_dir": BASE_DIR,
            "data_dir": DATA_DIR,
            "memory_file": MEMORY_FILE
        },
        "streamlit": STREAMLIT_CONFIG,
        "emotion": EMOTION_CONFIG,
        "music": MUSIC_CONFIG,
        "healing": HEALING_CONFIG,
        "visual": VISUAL_CONFIG,
        "storage": STORAGE_CONFIG,
        "privacy": PRIVACY_CONFIG,
        "logging": LOGGING_CONFIG,
        "dev": DEV_CONFIG
    }
    
    if section:
        return configs.get(section, {})
    return configs

# 环境变量覆盖
def load_env_overrides():
    """加载环境变量覆盖"""
    # 可以通过环境变量覆盖某些配置
    if os.getenv("MIDNIGHT_ECHO_DEBUG"):
        DEV_CONFIG["debug_mode"] = True
    
    if os.getenv("MIDNIGHT_ECHO_DATA_DIR"):
        global DATA_DIR, MEMORY_FILE
        DATA_DIR = Path(os.getenv("MIDNIGHT_ECHO_DATA_DIR"))
        MEMORY_FILE = DATA_DIR / "memories.json"
        DATA_DIR.mkdir(exist_ok=True)

# 初始化时加载环境变量
load_env_overrides()
