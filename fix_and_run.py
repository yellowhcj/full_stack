# fix_and_run.py
import os
import sys
from pathlib import Path

# 移除可能冲突的外部Qt路径
if 'E:\\Qt\\6.7.2\\mingw_64\\bin' in os.environ['PATH']:
    paths = os.environ['PATH'].split(';')
    paths = [p for p in paths if not p.startswith('E:\\Qt')]
    os.environ['PATH'] = ';'.join(paths)
    print("已移除外部Qt路径")

# 添加Anaconda环境中的必要路径
env_dir = Path(r"E:\\ProgramData\\anaconda3\\envs\\pytorch2.2.2")
paths_to_add = [
    env_dir / "Library" / "bin",
    env_dir / "Lib" / "site-packages" / "PySide6",
    env_dir / "Lib" / "site-packages" / "shiboken6",
    env_dir / "DLLs",
]

for path in paths_to_add:
    if path.exists():
        os.add_dll_directory(str(path))
        print(f"已添加DLL目录: {path}")

# 设置环境变量
os.environ['QT_PLUGIN_PATH'] = str(env_dir / "Lib" / "site-packages" / "PySide6" / "plugins")
os.environ['QT_QML_PATH'] = str(env_dir / "Lib" / "site-packages" / "PySide6" / "qml")

print("\n开始导入PySide6...")
try:
    from PySide6.QtWidgets import QApplication
    print("✓ PySide6 导入成功!")
    
    app = QApplication(sys.argv)
    print("✓ QApplication 创建成功!")
    
    # 运行主程序
    print("\n正在启动应用程序...")
    exec(open("src/main.py").read())
except Exception as e:
    print(f"✗ 错误: {e}")
    import traceback
    traceback.print_exc()