from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                              QFrame, QTableWidget, QTableWidgetItem, QHeaderView,
                              QPushButton, QLineEdit)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QColor

class GradesPage(QWidget):
    """我的成绩页面"""
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.load_grades()
        
    def setup_ui(self):
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)
        self.layout.setContentsMargins(24, 24, 24, 24)
        self.layout.setSpacing(20)
        
        # 标题
        header_layout = QHBoxLayout()
        title_label = QLabel("📝 我的成绩")
        title_label.setFont(QFont("Segoe UI", 20, QFont.Bold))
        title_label.setStyleSheet("color: #1E293B;")
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        
        # 统计卡片
        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(16)
        
        # 平均分卡片
        avg_card = QFrame()
        avg_card.setObjectName("statCard")
        avg_card.setFixedHeight(120)
        
        avg_layout = QVBoxLayout(avg_card)
        avg_layout.setContentsMargins(20, 20, 20, 20)
        
        avg_title = QLabel("平均成绩")
        avg_title.setFont(QFont("Segoe UI", 13))
        avg_title.setStyleSheet("color: #64748B;")
        
        avg_value_layout = QHBoxLayout()
        avg_value = QLabel("89.5")
        avg_value.setFont(QFont("Segoe UI", 28, QFont.Bold))
        avg_value.setStyleSheet("color: #F59E0B;")
        
        avg_unit = QLabel("分")
        avg_unit.setFont(QFont("Segoe UI", 14))
        avg_unit.setStyleSheet("color: #94A3B8; margin-top: 8px;")
        
        avg_value_layout.addWidget(avg_value)
        avg_value_layout.addWidget(avg_unit)
        avg_value_layout.addStretch()
        
        avg_layout.addWidget(avg_title)
        avg_layout.addLayout(avg_value_layout)
        
        # 总学分卡片
        credit_card = QFrame()
        credit_card.setObjectName("statCard")
        credit_card.setFixedHeight(120)
        
        credit_layout = QVBoxLayout(credit_card)
        credit_layout.setContentsMargins(20, 20, 20, 20)
        
        credit_title = QLabel("已获学分")
        credit_title.setFont(QFont("Segoe UI", 13))
        credit_title.setStyleSheet("color: #64748B;")
        
        credit_value_layout = QHBoxLayout()
        credit_value = QLabel("18")
        credit_value.setFont(QFont("Segoe UI", 28, QFont.Bold))
        credit_value.setStyleSheet("color: #10B981;")
        
        credit_unit = QLabel("分")
        credit_unit.setFont(QFont("Segoe UI", 14))
        credit_unit.setStyleSheet("color: #94A3B8; margin-top: 8px;")
        
        credit_value_layout.addWidget(credit_value)
        credit_value_layout.addWidget(credit_unit)
        credit_value_layout.addStretch()
        
        credit_layout.addWidget(credit_title)
        credit_layout.addLayout(credit_value_layout)
        
        stats_layout.addWidget(avg_card)
        stats_layout.addWidget(credit_card)
        
        self.layout.addLayout(header_layout)
        self.layout.addLayout(stats_layout)
        
        # 搜索框
        self.search_frame = QFrame()
        self.search_frame.setStyleSheet("QFrame { background-color: white; border-radius: 10px; padding: 10px; }")
        search_layout = QHBoxLayout(self.search_frame)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("搜索课程...")
        self.search_input.setStyleSheet("QLineEdit { padding: 5px; }")
        search_layout.addWidget(self.search_input)
        
        self.search_btn = QPushButton("搜索")
        self.search_btn.setStyleSheet("QPushButton { background-color: #4CAF50; color: white; padding: 5px 10px; border-radius: 5px; }")
        search_layout.addWidget(self.search_btn)
        
        # 将搜索框添加到主布局
        self.layout.addWidget(self.search_frame)
        
        # 成绩表格
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["课程名称", "授课教师", "平时成绩", "期末成绩", "总评成绩", "状态"])
        
        # 设置表头
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.Stretch)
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
        
        self.table.setAlternatingRowColors(True)
        self.table.setStyleSheet("""
            QTableWidget {
                background: white;
                border: 1px solid #E2E8F0;
                border-radius: 8px;
                alternate-background-color: #F8FAFC;
                gridline-color: #E2E8F0;
            }
            QTableWidget::item {
                padding: 16px;
                border-bottom: 1px solid #E2E8F0;
                text-align: center;
            }
            QTableWidget::item:selected {
                background: #EEF2FF;
                color: #4F46E5;
            }
        """)
        
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        
        self.layout.addWidget(self.table)
    
    def load_grades(self):
        """加载成绩数据（模拟）"""
        sample_grades = [
            ("高等数学", "张教授", "85", "92", "89", "已完成"),
            ("数据结构", "王教授", "88", "90", "89", "已完成"),
            ("英语", "李老师", "92", "88", "90", "已完成"),
            ("体育", "刘教练", "95", "95", "95", "已完成")
        ]
        
        self.table.setRowCount(len(sample_grades))
        
        for row_idx, (course_name, teacher, regular, final, total, status) in enumerate(sample_grades):
            # 课程名称
            item = QTableWidgetItem(course_name)
            item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            item.setFlags(item.flags() & ~Qt.ItemIsEditable)
            self.table.setItem(row_idx, 0, item)
            
            # 授课教师
            item = QTableWidgetItem(teacher)
            item.setTextAlignment(Qt.AlignCenter)
            item.setFlags(item.flags() & ~Qt.ItemIsEditable)
            self.table.setItem(row_idx, 1, item)
            
            # 平时成绩
            item = QTableWidgetItem(regular)
            item.setTextAlignment(Qt.AlignCenter)
            item.setFlags(item.flags() & ~Qt.ItemIsEditable)
            self.table.setItem(row_idx, 2, item)
            
            # 期末成绩
            item = QTableWidgetItem(final)
            item.setTextAlignment(Qt.AlignCenter)
            item.setFlags(item.flags() & ~Qt.ItemIsEditable)
            self.table.setItem(row_idx, 3, item)
            
            # 总评成绩
            item = QTableWidgetItem(total)
            item.setTextAlignment(Qt.AlignCenter)
            item.setFlags(item.flags() & ~Qt.ItemIsEditable)
            if float(total) >= 90:
                item.setForeground(QColor("#10B981"))
            elif float(total) >= 80:
                item.setForeground(QColor("#F59E0B"))
            else:
                item.setForeground(QColor("#EF4444"))
            self.table.setItem(row_idx, 4, item)
            
            # 状态
            item = QTableWidgetItem(status)
            item.setTextAlignment(Qt.AlignCenter)
            item.setFlags(item.flags() & ~Qt.ItemIsEditable)
            self.table.setItem(row_idx, 5, item)