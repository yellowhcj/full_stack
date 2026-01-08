"""
应用程序设置
"""
import json
import os
from pathlib import Path

class AppSettings:
    """应用程序设置类"""
    
    def __init__(self):
        self.config_dir = Path.home() / '.smart_course_system'
        self.config_file = self.config_dir / 'settings.json'
        self.settings = self.load_settings()
    
    def load_settings(self):
        """加载设置"""
        default_settings = {
            'database': {
                'host': '192.168.88.131',
                'port': 7654,
                'name': 'hcj',
                'user': 'hcj',
                'password': 'Hcj@20051014'
            },
            'app': {
                'theme': 'light',
                'language': 'zh_CN',
                'auto_login': False,
                'remember_me': False
            }
        }
        
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    user_settings = json.load(f)
                    # 合并默认设置和用户设置
                    return self.merge_settings(default_settings, user_settings)
            except:
                return default_settings
        else:
            return default_settings
    
    def merge_settings(self, default, user):
        """合并设置"""
        for key, value in user.items():
            if key in default and isinstance(value, dict) and isinstance(default[key], dict):
                self.merge_settings(default[key], value)
            else:
                default[key] = value
        return default
    
    def save_settings(self):
        """保存设置"""
        self.config_dir.mkdir(exist_ok=True)
        with open(self.config_file, 'w') as f:
            json.dump(self.settings, f, indent=2)
    
    def get(self, key, default=None):
        """获取设置值"""
        keys = key.split('.')
        value = self.settings
        for k in keys:
            if k in value:
                value = value[k]
            else:
                return default
        return value
    
    def set(self, key, value):
        """设置值"""
        keys = key.split('.')
        settings = self.settings
        for k in keys[:-1]:
            if k not in settings:
                settings[k] = {}
            settings = settings[k]
        settings[keys[-1]] = value
        self.save_settings()

# 全局设置实例
settings = AppSettings()