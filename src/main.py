import sys
import os
from pathlib import Path
from PySide6.QtWidgets import QApplication, QDialog

# 获取 src 目录和项目根目录
current_dir = Path(__file__).parent.absolute() # src/
project_root = current_dir.parent.absolute()   # root/

# 确保项目根目录在 path 中 (允许 import src.xxx)
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

# 确保 src 目录也在 path 中 (允许 import pages.xxx)
# 虽然推荐用 src.pages，但为了兼容性，把 src 也加上
if str(current_dir) not in sys.path:
    sys.path.insert(0, str(current_dir))

# 添加 DLL 路径 (保持你原有的逻辑)
env_dir = Path(sys.prefix)
paths_to_add = [
    env_dir / "Library" / "bin",
    env_dir / "Lib" / "site-packages" / "PySide6",
    env_dir / "Lib" / "site-packages" / "shiboken6",
    env_dir / "DLLs",
]
for path in paths_to_add:
    if path.exists():
        os.add_dll_directory(str(path))

# 导入数据库相关模块
try:
    from config.database import create_connection
    from database.init_tables import init_database_tables
except ImportError as e:
    print(f"导入数据库模块失败: {e}")
    print("请确保所有依赖已安装: pip install psycopg2-binary python-dotenv PySide6")

# 导入 UI 模块
try:
    # 绝对导入 (推荐)
    from src.login_window import LoginWindow
    from src.main_window import MainWindow
except ImportError:
    # 备用导入 (如果直接在src下运行)
    try:
        from login_window import LoginWindow
        from main_window import MainWindow
    except ImportError as e:
        print(f"严重错误: 无法导入主窗口或登录窗口: {e}")
        sys.exit(1)

def check_and_init_database():
    """检查并初始化数据库"""
    try:
        # 检查数据库连接
        connection = create_connection()
        if connection:
            print("✓ 数据库连接成功")
            connection.close()
            return True
        else:
            print("✗ 数据库连接失败")
            return False
    except Exception as e:
        print(f"数据库检查失败: {e}")
        return False

def main():
    """应用程序主函数"""
    app = QApplication(sys.argv)
    
    # 检查数据库连接
    print("检查数据库连接...")
    if not check_and_init_database():
        print("无法连接到数据库，请检查配置")
        sys.exit(1)
    
    # 显示登录窗口
    login_window = LoginWindow()
    
    # 设置窗口大小和标题
    login_window.setWindowTitle("智慧课程管理系统 - 登录")
    login_window.resize(450, 700)
    
    # 居中显示窗口
    screen_geometry = app.primaryScreen().availableGeometry()
    x = (screen_geometry.width() - login_window.width()) // 2
    y = (screen_geometry.height() - login_window.height()) // 2
    login_window.move(x, y)
    
    login_window.show()
    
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