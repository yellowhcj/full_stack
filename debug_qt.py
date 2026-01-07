import os
import sys
import ctypes
from pathlib import Path

def test_dll_loading():
    """测试加载 Qt DLL"""
    # PySide6 目录
    pyside_dir = Path(r"E:\\ProgramData\\anaconda3\\envs\\pytorch2.2.2\\Lib\\site-packages\\PySide6")
    
    # 尝试加载核心 DLL
    dlls_to_test = [
        "Qt6Core.dll",
        "Qt6Gui.dll",
        "Qt6Widgets.dll"
    ]
    
    for dll_name in dlls_to_test:
        dll_path = pyside_dir / dll_name
        print(f"测试 {dll_name}: {dll_path}")
        
        if not dll_path.exists():
            print(f"  ✗ 文件不存在")
            continue
            
        try:
            ctypes.CDLL(str(dll_path))
            print(f"  ✓ 加载成功")
        except Exception as e:
            print(f"  ✗ 加载失败: {e}")

def check_environment():
    """检查环境变量"""
    print("\n环境变量 PATH 中包含的 Qt 相关路径:")
    paths = os.environ['PATH'].split(';')
    qt_paths = [p for p in paths if 'Qt' in p or 'qt' in p or 'PySide' in p]
    for p in qt_paths:
        print(f"  {p}")

if __name__ == "__main__":
    print("=== PySide6 调试信息 ===")
    check_environment()
    print("\n=== 测试 DLL 加载 ===")
    test_dll_loading()