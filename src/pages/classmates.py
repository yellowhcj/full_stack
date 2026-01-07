from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                              QFrame, QListWidget, QListWidgetItem, QPushButton,
                              QLineEdit, QSizePolicy)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont, QColor

class ClassmatesPage(QWidget):
    """同学列表页面"""
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.load_classmates()
        
    def setup_ui(self):
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)
        self.layout.setContentsMargins(24, 24, 24, 24)
        self.layout.setSpacing(20)
        
        # 标题
        header_frame = QFrame()
        header_frame.setObjectName("headerFrame")
        header_frame.setStyleSheet("QFrame { background-color: white; border-radius: 10px; padding: 10px; }")
        self.header_layout = QHBoxLayout(header_frame)
        
        self.title_label = QLabel("👥 同学列表")
        self.title_label.setFont(QFont("Segoe UI", 20, QFont.Bold))
        self.title_label.setStyleSheet("color: #1E293B;")
        self.header_layout.addWidget(self.title_label)
        self.header_layout.addStretch()
        
        # 将标题添加到主布局
        self.layout.addWidget(header_frame)
        
        # 搜索框
        self.search_frame = QFrame()
        self.search_frame.setObjectName("searchFrame")
        self.search_frame.setStyleSheet("QFrame { background-color: white; border-radius: 10px; padding: 10px; }")
        search_layout = QHBoxLayout(self.search_frame)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("搜索同学...")
        self.search_input.setStyleSheet("QLineEdit { padding: 5px; }")
        search_layout.addWidget(self.search_input)
        
        self.search_btn = QPushButton("搜索")
        self.search_btn.setStyleSheet("QPushButton { background-color: #4CAF50; color: white; padding: 5px 10px; border-radius: 5px; }")
        search_layout.addWidget(self.search_btn)
        
        # 将搜索框添加到主布局
        self.layout.addWidget(self.search_frame)
        
        # 筛选栏
        filter_frame = QFrame()
        filter_frame.setStyleSheet("QFrame { background-color: white; border-radius: 10px; padding: 10px; }")
        self.filter_layout = QHBoxLayout()
        self.filter_layout.setSpacing(12)
        
        filter_items = ["全部", "同班同学", "同专业", "好友"]
        for text in filter_items:
            btn = QPushButton(text)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setCheckable(True)
            btn.setChecked(text == "全部")
            btn.setStyleSheet("""
                QPushButton {
                    background: #F1F5F9;
                    border: none;
                    border-radius: 16px;
                    color: #64748B;
                    font-size: 13px;
                    padding: 8px 16px;
                }
                QPushButton:checked {
                    background: #4F46E5;
                    color: white;
                }
                QPushButton:hover {
                    background: #E2E8F0;
                }
                QPushButton:checked:hover {
                    background: #4338CA;
                }
            """)
            self.filter_layout.addWidget(btn)
        
        self.filter_layout.addStretch()
        filter_frame.setLayout(self.filter_layout)
        # 将筛选栏添加到主布局
        self.layout.addWidget(filter_frame)
        
        # 同学列表
        self.list_widget = QListWidget()
        self.list_widget.setVerticalScrollMode(QListWidget.ScrollPerPixel)
        self.list_widget.setStyleSheet('''
            QListWidget {
                background: white;
                border: 1px solid #E2E8F0;
                border-radius: 8px;
                alternate-background-color: #F8FAFC;
            }
            QListWidget::item {
                height: 70px;
                border-bottom: 1px solid #E2E8F0;
                padding: 12px;
            }
            QListWidget::item:selected {
                background: #EEF2FF;
                color: #4F46E5;
            }
        ''')
        self.list_widget.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        
        # 底部栏
        bottom_bar = QFrame()
        bottom_bar.setStyleSheet("QFrame { background-color: #F1F5F9; border-top: 1px solid #E2E8F0; padding: 12px; }")
        bottom_layout = QHBoxLayout()
        bottom_layout.setSpacing(12)
        
        self.total_label = QLabel()
        self.total_label.setStyleSheet("color: #64748B;")
        self.update_total_count()
        bottom_layout.addWidget(self.total_label)
        
        bottom_bar.setLayout(bottom_layout)
        
        # 将同学列表添加到主布局（占据主要空间）
        self.layout.addWidget(self.list_widget, 1)
        
        # 将底部栏添加到主布局
        self.layout.addWidget(bottom_bar)
    
    def update_total_count(self):
        """更新同学总数显示"""
        count = self.list_widget.count()
        self.total_label.setText(f"共 {count} 位同学")
    
    def load_classmates(self):
        """加载同学数据（模拟）"""
        sample_classmates = [
            ("张三", "20230001", "计算机科学与技术", "在线"),
            ("李四", "20230002", "软件工程", "离线"),
            ("王五", "20230003", "网络工程", "在线"),
            ("赵六", "20230004", "信息安全", "离线"),
            ("钱七", "20230005", "物联网", "在线"),
            ("孙八", "20230006", "人工智能", "离线")
        ]
        
        for name, student_id, major, status in sample_classmates:
            item = QListWidgetItem()
            item.setSizeHint(QSize(0, 70))
            
            widget = QWidget()
            widget_layout = QHBoxLayout(widget)
            widget_layout.setContentsMargins(12, 12, 12, 12)
            
            # 头像区域
            avatar_frame = QFrame()
            avatar_frame.setFixedSize(46, 46)
            avatar_frame.setStyleSheet("""
                QFrame {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                        stop:0 #4F46E5, stop:1 #7C3AED);
                    border-radius: 23px;
                    color: white;
                    font-weight: bold;
                    font-size: 18px;
                }
            """)
            
            avatar_label = QLabel(name[0])
            avatar_label.setAlignment(Qt.AlignCenter)
            avatar_label.setStyleSheet("color: white; font-weight: bold; font-size: 18px;")
            
            avatar_layout = QVBoxLayout(avatar_frame)
            avatar_layout.addWidget(avatar_label)
            avatar_layout.setAlignment(Qt.AlignCenter)
            
            # 信息区域
            info_layout = QVBoxLayout()
            info_layout.setSpacing(4)
            
            name_label = QLabel(name)
            name_label.setFont(QFont("Segoe UI", 14, QFont.Bold))
            name_label.setStyleSheet("color: #1E293B;")
            
            id_major_layout = QHBoxLayout()
            id_label = QLabel(f"{student_id} | {major}")
            id_label.setFont(QFont("Segoe UI", 12))
            id_label.setStyleSheet("color: #64748B;")
            id_major_layout.addWidget(id_label)
            id_major_layout.addStretch()
            
            # 状态
            status_layout = QHBoxLayout()
            status_dot = QLabel("●")
            status_dot.setStyleSheet(f"color: {'#10B981' if status == '在线' else '#94A3B8'}; font-size: 12px;")
            status_label = QLabel(status)
            status_label.setFont(QFont("Segoe UI", 12))
            status_label.setStyleSheet(f"color: {'#10B981' if status == '在线' else '#94A3B8'};")
            status_layout.addWidget(status_dot)
            status_layout.addWidget(status_label)
            status_layout.addStretch()
            
            info_layout.addWidget(name_label)
            info_layout.addLayout(id_major_layout)
            info_layout.addLayout(status_layout)
            
            # 操作按钮
            action_layout = QVBoxLayout()
            message_btn = QPushButton("发消息")
            message_btn.setFixedSize(80, 30)
            message_btn.setCursor(Qt.PointingHandCursor)
            message_btn.setStyleSheet("""
                QPushButton {
                    background: #EEF2FF;
                    border: 1px solid #C7D2FE;
                    border-radius: 6px;
                    color: #4F46E5;
                    font-size: 12px;
                }
                QPushButton:hover {
                    background: #E0E7FF;
                    border-color: #A5B4FC;
                }
            """)
            
            add_friend_btn = QPushButton("加好友")
            add_friend_btn.setFixedSize(80, 30)
            add_friend_btn.setCursor(Qt.PointingHandCursor)
            add_friend_btn.setStyleSheet("""
                QPushButton {
                    background: #10B981;
                    border: none;
                    border-radius: 6px;
                    color: white;
                    font-size: 12px;
                }
                QPushButton:hover {
                    background: #059669;
                }
            """)
            
            action_layout.addWidget(message_btn)
            action_layout.addWidget(add_friend_btn)
            
            widget_layout.addWidget(avatar_frame)
            widget_layout.addLayout(info_layout)
            widget_layout.addLayout(action_layout)
            
            self.list_widget.addItem(item)
            self.list_widget.setItemWidget(item, widget)