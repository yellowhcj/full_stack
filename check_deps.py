import os
import pefile
from pathlib import Path

def check_dependencies(dll_path):
    """检查 DLL 依赖"""
    try:
        pe = pefile.PE(str(dll_path))
        
        print(f"\n检查: {dll_path.name}")
        print(f"入口点: {hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint)}")
        print(f"子系统: {pe.OPTIONAL_HEADER.Subsystem}")
        
        if hasattr(pe, 'DIRECTORY_ENTRY_IMPORT'):
            print("\n依赖的 DLL:")
            for entry in pe.DIRECTORY_ENTRY_IMPORT:
                print(f"  - {entry.dll.decode()}")
    except Exception as e:
        print(f"解析失败: {e}")

# 检查重要的 DLL
pyside_dir = Path(r"E:\\ProgramData\\anaconda3\\envs\\pytorch2.2.2\\Lib\\site-packages\\PySide6")

for dll in ["Qt6Core.dll", "Qt6Gui.dll", "Qt6Widgets.dll"]:
    dll_path = pyside_dir / dll
    if dll_path.exists():
        check_dependencies(dll_path)