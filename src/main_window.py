from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                              QLabel, QPushButton, QFrame, QStackedWidget, 
                              QMessageBox, QTabWidget, QGraphicsDropShadowEffect)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QColor, QAction

# 检查页面模块是否存在，如果不存在则创建简单占位页面
try:
    from pages.dashboard import DashboardPage
    HAS_DASHBOARD = True
except ImportError as e:
    HAS_DASHBOARD = False
    print(f"警告: DashboardPage 模块未找到 {e}，将使用占位页面")

try:
    from pages.courses import CoursesPage
    HAS_COURSES = True
except ImportError as e:
    HAS_COURSES = False
    print(f"警告: CoursesPage 模块未找到 {e}，将使用占位页面")

try:
    from pages.timetable import TimetablePage
    HAS_TIMETABLE = True
except ImportError as e:
    HAS_TIMETABLE = False
    print(f"警告: TimetablePage 模块未找到 {e}，将使用占位页面")

try:
    from pages.grades import GradesPage
    HAS_GRADES = True
except ImportError as e:
    HAS_GRADES = False
    print(f"警告: GradesPage 模块未找到 {e}，将使用占位页面")

try:
    from pages.classmates import ClassmatesPage
    HAS_CLASSMATES = True
except ImportError as e:
    HAS_CLASSMATES = False
    print(f"警告: ClassmatesPage 模块未找到 {e}，将使用占位页面")

try:
    from pages.settings import SettingsPage
    HAS_SETTINGS = True
except ImportError as e:
    HAS_SETTINGS = False
    print(f"警告: SettingsPage 模块未找到 {e}，将使用占位页面")

try:
    from pages.help import HelpPage
    HAS_HELP = True
except ImportError as e:
    HAS_HELP = False
    print(f"警告: HelpPage 模块未找到 {e}，将使用占位页面")


class HeaderWidget(QWidget):
    """顶部标题栏"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent = parent
        self.setup_ui()
        
    def setup_ui(self):
        self.setFixedHeight(60)
        self.setObjectName("header")
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 0, 20, 0)
        
        # 应用标题
        title_layout = QHBoxLayout()
        title_layout.setSpacing(12)
        
        icon_label = QLabel("🎓")
        icon_label.setFont(QFont("Segoe UI", 18))
        
        title_label = QLabel("智慧课程管理系统")
        title_label.setFont(QFont("Segoe UI", 16, QFont.Bold))
        title_label.setStyleSheet("color: #1E293B;")
        
        title_layout.addWidget(icon_label)
        title_layout.addWidget(title_label)
        
        layout.addLayout(title_layout)
        layout.addStretch()
        
        # 用户信息
        user_layout = QHBoxLayout()
        user_layout.setSpacing(12)
        
        user_icon = QLabel("👤")
        user_icon.setFont(QFont("Segoe UI", 14))
        
        user_info = QLabel("张三")
        user_info.setFont(QFont("Segoe UI", 12))
        user_info.setStyleSheet("color: #475569;")
        
        logout_btn = QPushButton("退出")
        logout_btn.setFixedSize(70, 32)
        logout_btn.setCursor(Qt.PointingHandCursor)
        logout_btn.clicked.connect(self.parent.close)
        logout_btn.setStyleSheet("""
            QPushButton {
                background: #F1F5F9;
                border: 1px solid #E2E8F0;
                border-radius: 6px;
                color: #475569;
                font-size: 12px;
                padding: 6px 12px;
            }
            QPushButton:hover {
                background: #E2E8F0;
                border-color: #CBD5E1;
            }
        """)
        
        user_layout.addWidget(user_icon)
        user_layout.addWidget(user_info)
        user_layout.addWidget(logout_btn)
        
        layout.addLayout(user_layout)
        
        self.setStyleSheet("""
            #header {
                background: white;
                border-bottom: 1px solid #E2E8F0;
            }
        """)


class SidebarButton(QPushButton):
    """侧边栏按钮"""
    def __init__(self, text, icon=None):
        super().__init__(text)
        self.icon = icon
        self.is_active = False
        self.setup_ui()
        
    def setup_ui(self):
        self.setCursor(Qt.PointingHandCursor)
        self.setFixedHeight(45)
        
        self.update_style()
    
    def update_style(self):
        if self.is_active:
            self.setStyleSheet("""
                QPushButton {
                    background: #EEF2FF;
                    border: none;
                    border-radius: 8px;
                    color: #4F46E5;
                    font-size: 14px;
                    font-weight: 500;
                    padding-left: 16px;
                    text-align: left;
                }
                QPushButton:hover {
                    background: #E0E7FF;
                }
            """)
        else:
            self.setStyleSheet("""
                QPushButton {
                    background: transparent;
                    border: none;
                    border-radius: 8px;
                    color: #64748B;
                    font-size: 14px;
                    padding-left: 16px;
                    text-align: left;
                }
                QPushButton:hover {
                    background: #F8FAFC;
                    color: #475569;
                }
            """)


class SidebarWidget(QWidget):
    """侧边栏"""
    def __init__(self, parent=None, main_window=None):
        super().__init__(parent)
        self.main_window = main_window  # 保存MainWindow引用
        self.buttons = []
        self.current_button = None
        self.setup_ui()
        
    def setup_ui(self):
        self.setFixedWidth(220)
        self.setObjectName("sidebar")
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 20, 12, 20)
        layout.setSpacing(8)
        
        # 用户信息卡片
        user_card = QFrame()
        user_card.setObjectName("userCard")
        user_card.setFixedHeight(100)
        
        user_layout = QVBoxLayout(user_card)
        user_layout.setContentsMargins(16, 16, 16, 16)
        
        user_name = QLabel("张三 同学")
        user_name.setFont(QFont("Segoe UI", 14, QFont.Bold))
        user_name.setStyleSheet("color: #1E293B;")
        
        user_id = QLabel("学号: 20230001")
        user_id.setFont(QFont("Segoe UI", 11))
        user_id.setStyleSheet("color: #64748B;")
        
        user_major = QLabel("计算机科学与技术")
        user_major.setFont(QFont("Segoe UI", 11))
        user_major.setStyleSheet("color: #64748B;")
        
        user_layout.addWidget(user_name)
        user_layout.addWidget(user_id)
        user_layout.addWidget(user_major)
        
        layout.addWidget(user_card)
        layout.addSpacing(20)
        
        # 菜单按钮
        menu_items = [
            ("📊 仪表盘", "dashboard"),
            ("📚 课程选择", "courses"),
            ("📖 我的课表", "timetable"),
            ("📝 我的成绩", "grades"),
            ("👥 同学列表", "classmates"),
            ("⚙️ 系统设置", "settings"),
            ("ℹ️ 帮助中心", "help")
        ]
        
        for text, action in menu_items:
            btn = SidebarButton(text)
            btn.clicked.connect(lambda checked, a=action: self.on_button_click(a))
            self.buttons.append(btn)
            layout.addWidget(btn)
        
        layout.addStretch()
        
        # 系统状态
        status_frame = QFrame()
        status_frame.setObjectName("statusFrame")
        status_frame.setFixedHeight(60)
        
        status_layout = QVBoxLayout(status_frame)
        status_layout.setContentsMargins(12, 8, 12, 8)
        
        status_label = QLabel("系统状态")
        status_label.setFont(QFont("Segoe UI", 10))
        status_label.setStyleSheet("color: #94A3B8;")
        
        status_indicator = QLabel("● 运行正常")
        status_indicator.setFont(QFont("Segoe UI", 9))
        status_indicator.setStyleSheet("color: #10B981;")
        
        status_layout.addWidget(status_label)
        status_layout.addWidget(status_indicator)
        
        layout.addWidget(status_frame)
        
        self.setStyleSheet("""
            #sidebar {
                background: white;
                border-right: 1px solid #E2E8F0;
            }
            #userCard {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #4F46E5, stop:1 #7C3AED);
                border-radius: 12px;
            }
            #statusFrame {
                background: #F8FAFC;
                border-radius: 8px;
                border: 1px solid #E2E8F0;
            }
        """)
        
        # 默认激活第一个按钮
        if self.buttons:
            self.set_active_button(self.buttons[0])
    
    def set_active_button(self, button):
        """设置活动按钮"""
        if self.current_button:
            self.current_button.is_active = False
            self.current_button.update_style()
        
        button.is_active = True
        button.update_style()
        self.current_button = button
    
    def on_button_click(self, action):
        """处理按钮点击"""
        for btn in self.buttons:
            if btn.sender() == btn:
                self.set_active_button(btn)
                break
        
        if self.main_window:
            self.main_window.switch_page(action)

class MainWindow(QMainWindow):
    """主窗口类"""
    
    def __init__(self, user_data=None):
        super().__init__()
        self.user_data = user_data or {}
        self.setWindowTitle("智慧课程管理系统")
        self.setGeometry(100, 100, 1400, 900)
        self.setMinimumSize(1200, 800)
        self.setup_ui()
        self.setup_menu()
        
    def setup_ui(self):
        """设置用户界面"""
        # 中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 主布局
        main_layout = QHBoxLayout(central_widget)
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # 侧边栏
        self.sidebar = SidebarWidget(parent=self, main_window=self)  # 传递MainWindow实例
        main_layout.addWidget(self.sidebar)
        
        # 右侧内容区域
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        right_layout.setSpacing(0)
        right_layout.setContentsMargins(0, 0, 0, 0)
        
        # 顶部标题栏
        self.header = HeaderWidget(self)
        right_layout.addWidget(self.header)
        
        # 页面堆栈
        self.stack = QStackedWidget()
        right_layout.addWidget(self.stack)
        
        main_layout.addWidget(right_widget)
        
        # 设置样式
        central_widget.setStyleSheet("""
            QMainWindow {
                background: #F1F5F9;
            }
        """)
        
        # 创建页面映射表
        self.page_map = {
            "dashboard": DashboardPage,
            "courses": CoursesPage,
            "timetable": TimetablePage,
            "grades": GradesPage,
            "classmates": ClassmatesPage,
            "settings": SettingsPage,
            "help": HelpPage
        }
        
        # 默认显示仪表盘
        self.switch_page("dashboard")
    
    def switch_page(self, page_name):
        """切换页面"""
        try:
            print(f"[DEBUG] 开始切换页面: {page_name}")
            
            # 检查页面名称是否存在
            if page_name not in self.page_map:
                print(f"[ERROR] 页面不存在: {page_name}")
                return
            
            # 创建新页面实例
            new_page = self.page_map[page_name]()
            print(f"[DEBUG] 创建新页面实例: {page_name.title()}Page")
            
            # 添加到堆栈并显示
            self.stack.addWidget(new_page)
            self.stack.setCurrentWidget(new_page)
            print(f"[DEBUG] 成功切换到页面: {page_name.title()}Page")
            
        except Exception as e:
            print(f"[ERROR] 切换页面时发生异常: {str(e)}")
            import traceback
            traceback.print_exc()
    
    def setup_menu(self):
        """设置菜单栏"""
        menubar = self.menuBar()
        
        # 文件菜单
        file_menu = menubar.addMenu("文件")
        
        export_action = QAction("导出数据", self)
        export_action.setShortcut("Ctrl+E")
        file_menu.addAction(export_action)
        
        print_action = QAction("打印", self)
        print_action.setShortcut("Ctrl+P")
        file_menu.addAction(print_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("退出", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # 编辑菜单
        edit_menu = menubar.addMenu("编辑")
        
        preferences_action = QAction("首选项", self)
        edit_menu.addAction(preferences_action)
        
        # 帮助菜单
        help_menu = menubar.addMenu("帮助")
        
        help_action = QAction("使用手册", self)
        help_action.setShortcut("F1")
        help_menu.addAction(help_action)
        
        about_action = QAction("关于", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def show_about(self):
        """显示关于对话框"""
        QMessageBox.about(self, "关于智慧课程管理系统",
            "<h3>智慧课程管理系统 v2.0</h3>"
            "<p>一个现代化的课程管理和选课系统</p>"
            "<p>© 2024 智慧教育科技 版权所有</p>"
            "<p>版本：2.0.0 (Build 2024.01)</p>"
            "<p>技术支持：support@smart-edu.com</p>")
    
    def closeEvent(self, event):
        """关闭事件处理"""
        reply = QMessageBox.question(
            self, "确认退出",
            "确定要退出系统吗？",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()
