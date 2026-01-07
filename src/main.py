import sys
import os
from pathlib import Path

# 将项目根目录添加到sys.path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

# 添加PySide6所需的所有DLL目录
env_dir = Path(sys.prefix)
paths_to_add = [
    env_dir / "Library" / "bin",  # Anaconda Qt DLLs
    env_dir / "Lib" / "site-packages" / "PySide6",
    env_dir / "Lib" / "site-packages" / "shiboken6",
    env_dir / "DLLs",  # Python自带的DLLs
]

for path in paths_to_add:
    if path.exists():
        os.add_dll_directory(str(path))

from PySide6.QtWidgets import QApplication, QDialog

# 使用绝对导入替代相对导入
from login_window import LoginWindow
from main_window import MainWindow

def main():
    """应用程序主函数"""
    app = QApplication(sys.argv)
    
    # 显示登录窗口
    login_window = LoginWindow()
    login_window.showFullScreen()
    if login_window.exec() == QDialog.Accepted:
        # 登录成功，显示主窗口
        main_window = MainWindow()
        main_window.show()
        sys.exit(app.exec())
    else:
        # 登录取消，退出应用
        sys.exit(0)

if __name__ == "__main__":
    main()