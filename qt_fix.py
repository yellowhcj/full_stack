# qt_fix.py
import os
import sys
from pathlib import Path

def fix_qt_environment():
    """修复 Qt 环境"""
    env_dir = Path(r"E:\\ProgramData\\anaconda3\\envs\\pytorch2.2.2")
    
    # 需要添加的所有可能路径
    paths_to_add = [
        env_dir / "Library" / "bin",
        env_dir / "Lib" / "site-packages" / "PySide6",
        env_dir / "Lib" / "site-packages" / "shiboken6",
        env_dir / "DLLs",  # Python 自带的 DLL
    ]
    
    # 添加到 PATH
    for path in paths_to_add:
        if path.exists():
            os.add_dll_directory(str(path))
            sys.path.insert(0, str(path))
            print(f"已添加路径: {path}")
    
    # 设置 Qt 插件路径
    plugin_path = env_dir / "Lib" / "site-packages" / "PySide6" / "plugins"
    if plugin_path.exists():
        os.environ['QT_PLUGIN_PATH'] = str(plugin_path)
        print(f"设置 QT_PLUGIN_PATH: {plugin_path}")
    
    # 设置 Qt QML 路径
    qml_path = env_dir / "Lib" / "site-packages" / "PySide6" / "qml"
    if qml_path.exists():
        os.environ['QT_QML_PATH'] = str(qml_path)
        print(f"设置 QT_QML_PATH: {qml_path}")

# 在导入 PySide6 之前调用
fix_qt_environment()

# 现在导入 PySide6
try:
    from PySide6.QtWidgets import QApplication
    print("✓ PySide6 导入成功!")
except ImportError as e:
    print(f"✗ 导入失败: {e}")
    import traceback
    traceback.print_exc()