import sys
import os
from pathlib import Path

# 添加可能的DLL目录
env_dir = Path(r"E:\ProgramData\anaconda3\envs\pytorch2.2.2")
paths_to_add = [
    env_dir / "Library" / "bin",
    env_dir / "Lib" / "site-packages" / "PySide6",
    env_dir / "Lib" / "site-packages" / "shiboken6",
    env_dir / "DLLs",
]

for path in paths_to_add:
    if path.exists():
        os.add_dll_directory(str(path))
        print(f"已添加路径: {path}")

try:
    from PySide6.QtWidgets import QApplication, QLabel
    print("✓ PySide6 导入成功!")
    
    app = QApplication(sys.argv)
    label = QLabel("Hello, World!")
    label.show()
    print("✓ 创建GUI组件成功")
    
    # 不运行app.exec()，以免阻塞
except Exception as e:
    print(f"✗ 导入失败: {e}")
    import traceback
    traceback.print_exc()