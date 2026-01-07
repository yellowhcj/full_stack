import sys
import os
from pathlib import Path

# 将项目根目录添加到sys.path
project_root = Path(__file__).parent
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

from PySide6.QtWidgets import QApplication, QDialog, QMainWindow, QSplashScreen, QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPixmap, QFont

# 导入自定义模块
from src.login_window import LoginWindow
from src.main_window import MainWindow

class SplashScreen(QSplashScreen):
    """启动画面"""
    def __init__(self):
        super().__init__()
        self.setup_ui()
        
    def setup_ui(self):
        # 创建一个简单的启动画面
        pixmap = QPixmap(600, 400)
        pixmap.fill(Qt.white)
        
        self.setPixmap(pixmap)
        self.setWindowFlags(Qt.WindowStaysOnTopHint | Qt.FramelessWindowHint)
        
        # 显示启动信息
        self.showMessage(
            "正在启动智慧课程管理系统...",
            Qt.AlignBottom | Qt.AlignHCenter,
            Qt.black
        )

def main():
    """应用程序主函数"""
    app = QApplication(sys.argv)
    
    # 设置应用程序样式
    app.setStyle("Fusion")
    
    # 设置应用程序字体
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    # 显示启动画面
    splash = SplashScreen()
    splash.show()
    
    # 显示登录窗口
    login_window = LoginWindow()
    
    # 模拟加载时间
    QTimer.singleShot(1500, lambda: splash.close())
    QTimer.singleShot(1600, lambda: login_window.show())
    
    # 登录验证
    if login_window.exec() == QDialog.Accepted:
        # 登录成功，显示主窗口
        user_data = getattr(login_window, 'user_data', {})
        main_window = MainWindow(user_data)
        
        # 延迟显示主窗口，确保启动画面完全消失
        QTimer.singleShot(100, lambda: main_window.showMaximized())
        
        sys.exit(app.exec())
    else:
        # 登录取消，退出应用
        sys.exit(0)

if __name__ == "__main__":
    main()