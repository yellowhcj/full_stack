from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                              QFrame, QPushButton, QLineEdit, QListWidget,
                              QListWidgetItem)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QColor

class HelpPage(QWidget):
    """帮助中心页面"""
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)  # 直接在初始化时创建并设置主布局
        self.layout.setContentsMargins(24, 24, 24, 24)
        self.layout.setSpacing(20)
        self.setup_ui()
        
    def setup_ui(self):
        
        # 标题
        header_frame = QFrame()
        header_layout = QHBoxLayout(header_frame)  # 使用局部变量，直接关联到header_frame
        header_layout.setContentsMargins(0, 0, 0, 0)  # 清理内部边距
        self.title_label = QLabel("ℹ️ 帮助中心")  # 保存为实例变量
        self.title_label.setFont(QFont("Segoe UI", 20, QFont.Bold))
        self.title_label.setStyleSheet("color: #1E293B;")
        header_layout.addWidget(self.title_label)
        header_layout.addStretch()
        
        # 将标题添加到主布局
        self.layout.addWidget(header_frame)
        
        # 搜索框
        self.search_frame = QFrame()
        self.search_frame.setObjectName("searchFrame")
        search_layout = QHBoxLayout(self.search_frame)
        search_layout.setContentsMargins(16, 12, 16, 12)  # 统一设置边距，移除内嵌padding
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("搜索帮助内容...")  # 更新占位符文本
        self.search_input.setStyleSheet("""
            QLineEdit {
                padding: 10px 16px;
                border: 1px solid #E2E8F0;
                border-radius: 6px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border: 2px solid #4F46E5;  /* 添加聚焦状态样式 */
            }
        """)
        search_layout.addWidget(self.search_input)
        
        self.search_btn = QPushButton("搜索")
        self.search_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                padding: 10px 16px;
                border-radius: 6px;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        search_layout.addWidget(self.search_btn)
        
        # 将搜索框添加到主布局
        self.layout.addWidget(self.search_frame)
        
        # 内容区域
        self.content_layout = QHBoxLayout()
        
        # 左侧导航
        self.nav_frame = QFrame()
        self.nav_frame.setFixedWidth(200)
        self.nav_frame.setStyleSheet("""
            QFrame {
                background: #F8FAFC;
                border: 1px solid #E2E8F0;
                border-radius: 8px;
            }
        """)
        
        nav_layout = QVBoxLayout(self.nav_frame)
        nav_layout.setContentsMargins(12, 12, 12, 12)
        nav_layout.setSpacing(8)
        
        categories = ["新手指南", "常见问题", "操作教程", "联系支持"]
        for category in categories:
            btn = QPushButton(category)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setCheckable(True)
            btn.setChecked(category == "新手指南")
            btn.setStyleSheet("""
                QPushButton {
                    background: transparent;
                    border: none;
                    border-radius: 6px;
                    text-align: left;
                    padding: 12px 16px;
                    font-size: 14px;
                    color: #64748B;
                }
                QPushButton:checked {
                    background: #EEF2FF;
                    color: #4F46E5;
                    font-weight: 500;
                }
                QPushButton:hover {
                    background: #F1F5F9;
                }
            """)
            nav_layout.addWidget(btn)
        
        # 右侧内容
        self.content_frame = QFrame()
        self.content_frame.setStyleSheet("""
            QFrame {
                background: white;
                border: 1px solid #E2E8F0;
                border-radius: 8px;
            }
        """)
        self.content_frame_layout = QVBoxLayout(self.content_frame)  # 直接将布局设置给content_frame
        self.content_frame_layout.setContentsMargins(20, 20, 20, 20)  # 设置内容边距
        
        # 新手指南内容
        guide_title = QLabel("新手指南")
        guide_title.setFont(QFont("Segoe UI", 18, QFont.Bold))
        guide_title.setStyleSheet("color: #1E293B;")
        
        guide_content = QLabel("欢迎使用智慧课程管理系统！\n\n1. 首先在左侧菜单中选择\"仪表盘\"查看系统概览\n2. 点击\"课程选择\"浏览可选课程并进行选课\n3. 在\"我的课表\"中查看您的课程安排\n4. 定期检查\"我的成绩\"了解学习进展\n5. 通过\"同学列表\"与同学交流互动\n6. 在\"系统设置\"中管理个人信息和偏好设置")
        guide_content.setFont(QFont("Segoe UI", 12))
        guide_content.setStyleSheet("color: #64748B; line-height: 1.6;")
        guide_content.setWordWrap(True)
        
        self.content_frame_layout.addWidget(guide_title)
        self.content_frame_layout.addWidget(guide_content)
        self.content_frame_layout.addStretch()
        
        # 4. 将所有组件添加到主布局
        self.layout.addWidget(header_frame)
        self.layout.addWidget(self.search_frame)
        self.layout.addLayout(self.content_layout)
        # 将导航和内容框架添加到内容布局
        self.content_layout.addWidget(self.nav_frame)
        self.content_layout.addWidget(self.content_frame, 1)