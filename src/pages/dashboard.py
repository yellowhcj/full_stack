from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                              QFrame, QTableWidget, QTableWidgetItem, QHeaderView,
                              QPushButton, QGroupBox)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QColor
from datetime import datetime

class DashboardPage(QWidget):
    """仪表盘页面"""
    def __init__(self):
        super().__init__()
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(20)
        
        # 欢迎标题
        header_layout = QVBoxLayout()
        header_layout.setSpacing(8)
        
        welcome_label = QLabel("欢迎回来，张三同学！")
        welcome_label.setFont(QFont("Segoe UI", 24, QFont.Bold))
        welcome_label.setStyleSheet("color: #1E293B;")
        
        # 日期显示
        date_layout = QHBoxLayout()
        date_layout.addStretch()
        date_label = QLabel(datetime.now().strftime("%Y年%m月%d日 %A"))
        date_label.setFont(QFont("Segoe UI", 12))
        date_label.setStyleSheet("color: #64748B;")
        date_layout.addWidget(date_label)
        date_layout.addStretch()
        
        header_layout.addWidget(welcome_label)
        header_layout.addLayout(date_layout)
        
        layout.addLayout(header_layout)
        
        # 统计卡片
        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(16)
        
        stats_data = [
            ("已选课程", "5", "#4F46E5", "门"),
            ("本学期学分", "18", "#10B981", "分"),
            ("平均成绩", "89.5", "#F59E0B", "分"),
            ("出勤率", "96.2", "#EF4444", "%")
        ]
        
        for title, value, color, unit in stats_data:
            card = self.create_stat_card(title, value, color, unit)
            stats_layout.addWidget(card)
        
        layout.addLayout(stats_layout)
        
        # 课程表和通知
        middle_layout = QHBoxLayout()
        middle_layout.setSpacing(16)
        
        # 今日课程
        today_courses = self.create_today_courses()
        middle_layout.addWidget(today_courses, 2)
        
        # 系统通知
        notifications = self.create_notifications()
        middle_layout.addWidget(notifications, 1)
        
        layout.addLayout(middle_layout)
        
        # 快速操作
        quick_actions = self.create_quick_actions()
        layout.addWidget(quick_actions)
    
    def create_stat_card(self, title, value, color, unit):
        """创建统计卡片"""
        card = QFrame()
        card.setObjectName("statCard")
        card.setMinimumHeight(120)
        
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 20, 20, 20)
        
        title_label = QLabel(title)
        title_label.setFont(QFont("Segoe UI", 13))
        title_label.setStyleSheet("color: #64748B;")
        
        value_layout = QHBoxLayout()
        
        value_label = QLabel(value)
        value_label.setFont(QFont("Segoe UI", 28, QFont.Bold))
        value_label.setStyleSheet(f"color: {color};")
        
        unit_label = QLabel(unit)
        unit_label.setFont(QFont("Segoe UI", 14))
        unit_label.setStyleSheet("color: #94A3B8; margin-top: 8px;")
        
        value_layout.addWidget(value_label)
        value_layout.addWidget(unit_label)
        value_layout.addStretch()
        
        layout.addWidget(title_label)
        layout.addLayout(value_layout)
        
        card.setStyleSheet(f"""
            #statCard {{
                background: white;
                border-radius: 12px;
                border: 1px solid #E2E8F0;
            }}
            #statCard:hover {{
                border-color: {color};
                box-shadow: 0 4px 12px rgba({int(color[1:3], 16)}, {int(color[3:5], 16)}, {int(color[5:7], 16)}, 0.1);
            }}
        """)
        
        return card
    
    def create_today_courses(self):
        """创建今日课程卡片"""
        card = QGroupBox("📅 今日课程")
        card.setStyleSheet(
            """
            QGroupBox {
                border: 1px solid #E2E8F0;
                border-radius: 10px;
                margin: 0;
                padding: 15px;
            }
            """
        )
        
        layout = QVBoxLayout(card)
        
        courses = [
            ("08:00-09:40", "高等数学", "张教授", "教学楼A301"),
            ("10:00-11:40", "数据结构", "王教授", "教学楼B205"),
            ("14:00-15:40", "英语", "李老师", "外语楼102")
        ]
        
        for time, name, teacher, location in courses:
            course_frame = QFrame()
            course_frame.setObjectName("courseFrame")
            course_frame.setFixedHeight(60)
            
            course_layout = QHBoxLayout(course_frame)
            course_layout.setContentsMargins(16, 8, 16, 8)
            
            time_label = QLabel(time)
            time_label.setFont(QFont("Segoe UI", 11, QFont.Medium))
            time_label.setStyleSheet("color: #4F46E5; min-width: 100px;")
            
            name_label = QLabel(name)
            name_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
            name_label.setStyleSheet("color: #1E293B;")
            
            teacher_label = QLabel(teacher)
            teacher_label.setFont(QFont("Segoe UI", 11))
            teacher_label.setStyleSheet("color: #64748B;")
            
            location_label = QLabel(location)
            location_label.setFont(QFont("Segoe UI", 11))
            location_label.setStyleSheet("color: #94A3B8;")
            
            course_layout.addWidget(time_label)
            course_layout.addWidget(name_label)
            course_layout.addStretch()
            course_layout.addWidget(teacher_label)
            course_layout.addWidget(location_label)
            
            layout.addWidget(course_frame)
        
        card.setStyleSheet("""
            QGroupBox {
                border: 1px solid #E2E8F0;
                border-radius: 12px;
                margin-top: 12px;
                padding-top: 10px;
                color: #1E293B;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
            #courseFrame {
                background: #F8FAFC;
                border-radius: 8px;
                border: 1px solid #E2E8F0;
            }
            #courseFrame:hover {
                background: #F1F5F9;
            }
        """)
        
        return card
    
    def create_notifications(self):
        """创建通知卡片"""
        card = QGroupBox("📢 系统通知")
        card.setFont(QFont("Segoe UI", 14, QFont.Bold))
        
        layout = QVBoxLayout(card)
        
        notifications = [
            ("重要", "选课系统将于本周五进行维护", "1小时前"),
            ("提醒", "期末考试成绩已发布", "3小时前"),
            ("普通", "下学期课程安排已公布", "1天前")
        ]
        
        for level, text, time in notifications:
            notif_frame = QFrame()
            notif_frame.setFixedHeight(50)
            
            notif_layout = QHBoxLayout(notif_frame)
            notif_layout.setContentsMargins(12, 8, 12, 8)
            
            level_color = "#EF4444" if level == "重要" else "#F59E0B" if level == "提醒" else "#6B7280"
            level_label = QLabel("●")
            level_label.setStyleSheet(f"color: {level_color}; font-size: 12px;")
            
            text_label = QLabel(text)
            text_label.setFont(QFont("Segoe UI", 11))
            text_label.setStyleSheet("color: #374151;")
            
            time_label = QLabel(time)
            time_label.setFont(QFont("Segoe UI", 10))
            time_label.setStyleSheet("color: #9CA3AF;")
            
            notif_layout.addWidget(level_label)
            notif_layout.addWidget(text_label)
            notif_layout.addStretch()
            notif_layout.addWidget(time_label)
            
            layout.addWidget(notif_frame)
        
        return card
    
    def create_quick_actions(self):
        """创建快速操作卡片"""
        card = QGroupBox("⚡ 快速操作")
        card.setFont(QFont("Segoe UI", 14, QFont.Bold))
        
        layout = QHBoxLayout(card)
        layout.setSpacing(12)
        
        actions = [
            ("📝 选课申请", "#4F46E5"),
            ("📖 查看课表", "#10B981"),
            ("📊 成绩查询", "#F59E0B"),
            ("📋 课程评价", "#EF4444"),
            ("💬 联系老师", "#8B5CF6")
        ]
        
        for text, color in actions:
            btn = QPushButton(text)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setFixedHeight(45)
            btn.setStyleSheet(f"""
                QPushButton {{
                    background: white;
                    border: 1px solid #E2E8F0;
                    border-radius: 8px;
                    color: #475569;
                    font-size: 13px;
                    padding: 8px 16px;
                }}
                QPushButton:hover {{
                    border-color: {color};
                    color: {color};
                    background: {color}10;
                }}
            """)
            layout.addWidget(btn)
        
        return card