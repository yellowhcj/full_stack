from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                              QFrame, QTableWidget, QTableWidgetItem, QHeaderView,
                              QPushButton)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QColor
import datetime

class TimetablePage(QWidget):
    """我的课表页面"""
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.setup_ui()
        
    def setup_ui(self):
        self.layout.setContentsMargins(24, 24, 24, 24)
        self.layout.setSpacing(20)
        
        # 标题
        header_layout = QHBoxLayout()
        title_label = QLabel("📖 我的课表")
        title_label.setFont(QFont("Segoe UI", 20, QFont.Bold))
        title_label.setStyleSheet("color: #1E293B;")
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        
        # 日期选择
        start_date = datetime.date(2024, 1, 1)
        end_date = start_date + datetime.timedelta(days=6)
        self.date_frame = QFrame()
        self.date_frame.setStyleSheet("QFrame { background-color: white; border-radius: 10px; padding: 10px; }")
        date_layout = QHBoxLayout(self.date_frame)
        
        self.prev_btn = QPushButton("上一周")
        self.prev_btn.setStyleSheet("QPushButton { background-color: #4CAF50; color: white; padding: 5px 10px; border-radius: 5px; }")
        date_layout.addWidget(self.prev_btn)
        
        self.week_label = QLabel(f"{start_date.strftime('%Y年%m月%d日')} - {end_date.strftime('%Y年%m月%d日')}")
        self.week_label.setAlignment(Qt.AlignCenter)
        date_layout.addWidget(self.week_label)
        
        self.next_btn = QPushButton("下一周")
        self.next_btn.setStyleSheet("QPushButton { background-color: #4CAF50; color: white; padding: 5px 10px; border-radius: 5px; }")
        date_layout.addWidget(self.next_btn)
        
        # 将日期框架添加到主布局
        self.layout.addWidget(self.date_frame)
        
        # 课表表格
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["", "周一", "周二", "周三", "周四", "周五"])
        
        # 设置表头
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        header.setDefaultAlignment(Qt.AlignCenter)
        header.setStyleSheet("""
            QHeaderView::section {
                background: #F8FAFC;
                border: none;
                border-bottom: 2px solid #E2E8F0;
                padding: 12px 16px;
                font-weight: 600;
                color: #475569;
            }
        """)
        
        self.table.verticalHeader().setVisible(False)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionMode(QTableWidget.NoSelection)
        
        # 设置表格样式
        self.table.setStyleSheet("""
            QTableWidget {
                background: white;
                border: 1px solid #E2E8F0;
                border-radius: 8px;
                gridline-color: #E2E8F0;
            }
            QTableWidget::item {
                padding: 16px;
                border-bottom: 1px solid #E2E8F0;
            }
        """)
        
        self.layout.addWidget(self.table)
        
        # 添加示例数据
        self.setup_timetable_example()
    
    def setup_timetable_example(self):
        """设置示例课表数据"""
        # 设置时间行
        time_slots = ["08:00-09:40", "10:00-11:40", "14:00-15:40", "16:00-17:40"]
        self.table.setRowCount(len(time_slots))
        
        for row_idx, time in enumerate(time_slots):
            time_item = QTableWidgetItem(time)
            time_item.setFont(QFont("Segoe UI", 11))
            time_item.setForeground(QColor("#64748B"))
            time_item.setTextAlignment(Qt.AlignCenter)
            time_item.setFlags(time_item.flags() & ~Qt.ItemIsEditable)
            self.table.setVerticalHeaderItem(row_idx, time_item)
        
        # 填充课程数据
        sample_courses = [
            (0, 1, "高等数学", "张教授", "教学楼A301"),
            (1, 2, "数据结构", "王教授", "教学楼B205"),
            (2, 0, "英语", "李老师", "外语楼102"),
            (3, 3, "体育", "刘教练", "体育馆")
        ]
        
        for row, col, name, teacher, location in sample_courses:
            course_widget = QWidget()
            course_layout = QVBoxLayout(course_widget)
            course_layout.setContentsMargins(8, 8, 8, 8)
            
            name_label = QLabel(name)
            name_label.setFont(QFont("Segoe UI", 11, QFont.Bold))
            name_label.setStyleSheet("color: #1E293B;")
            
            teacher_label = QLabel(teacher)
            teacher_label.setFont(QFont("Segoe UI", 10))
            teacher_label.setStyleSheet("color: #64748B;")
            
            location_label = QLabel(location)
            location_label.setFont(QFont("Segoe UI", 10))
            location_label.setStyleSheet("color: #94A3B8;")
            
            course_layout.addWidget(name_label)
            course_layout.addWidget(teacher_label)
            course_layout.addWidget(location_label)
            
            # 设置课程卡片样式
            course_widget.setStyleSheet("""
                QWidget {
                    background: #EEF2FF;
                    border-radius: 8px;
                    padding: 8px;
                }
            """)
            
            self.table.setCellWidget(row, col+1, course_widget)