from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                              QFrame, QPushButton, QLineEdit, QTableWidget,
                              QTableWidgetItem, QHeaderView, QComboBox)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QColor
import psycopg2
from config.database import DatabaseConfig

class CoursesPage(QWidget):
    """课程选择页面"""
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.load_courses()
        
    def setup_ui(self):
        # 创建主布局并设置到widget
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)
        self.layout.setContentsMargins(24, 24, 24, 24)
        self.layout.setSpacing(20)
        
        # 标题和搜索
        header_layout = QHBoxLayout()
        
        title_label = QLabel("📚 课程选择")
        title_label.setFont(QFont("Segoe UI", 20, QFont.Bold))
        title_label.setStyleSheet("color: #1E293B;")
        
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        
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
        
        self.layout.addLayout(header_layout)
        
        # 筛选栏
        filter_layout = QHBoxLayout()
        filter_layout.setSpacing(12)
        
        filter_items = [
            ("全部课程", True),
            ("专业课", False),
            ("选修课", False),
            ("体育课", False),
            ("已选课程", False),
            ("热门课程", False)
        ]
        
        for text, active in filter_items:
            btn = QPushButton(text)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setCheckable(True)
            btn.setChecked(active)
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
            filter_layout.addWidget(btn)
        
        filter_layout.addStretch()
        
        self.layout.addLayout(filter_layout)
        
        # 课程表格
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["课程编号", "课程名称", "授课教师", "学分", "时间地点", "操作"])
        
        # 设置表头
        header = self.table.horizontalHeader()
        header.setStretchLastSection(True)
        header.setDefaultAlignment(Qt.AlignLeft)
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
    
    def load_courses(self):
        """加载课程数据"""
        connection = None
        try:
            connection = psycopg2.connect(DatabaseConfig.get_connection_string())
            cursor = connection.cursor()
            
            # 先执行一个简单的查询测试连接
            cursor.execute("SELECT 1")
            print(f"[DEBUG] 数据库连接测试成功: {cursor.fetchone()}")
            
            # 查询所有课程
            cursor.execute("""
                SELECT id, name, instructor, created_at
                FROM courses
                ORDER BY name
            """)
            
            rows = cursor.fetchall()
            self.table.setRowCount(len(rows))
            
            for row_idx, row_data in enumerate(rows):
                # 课程编号（使用ID作为编号）
                item = QTableWidgetItem(str(row_data[0]))
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self.table.setItem(row_idx, 0, item)
                
                # 课程名称
                item = QTableWidgetItem(row_data[1])
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self.table.setItem(row_idx, 1, item)
                
                # 授课教师
                item = QTableWidgetItem(row_data[2])
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self.table.setItem(row_idx, 2, item)
                
                # 学分（模拟值，实际应用中应从数据库获取）
                item = QTableWidgetItem("2")
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self.table.setItem(row_idx, 3, item)
                
                # 时间地点（使用创建时间和instructor作为占位）
                time_location = f"{row_data[3].strftime('%m-%d')} | 教学楼A{row_data[0]%10+1}0{row_data[0]%10+1}"
                item = QTableWidgetItem(time_location)
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self.table.setItem(row_idx, 4, item)
                
                # 操作列
                widget = QWidget()
                widget_layout = QHBoxLayout(widget)
                widget_layout.setContentsMargins(0, 0, 0, 0)
                
                detail_btn = QPushButton("详情")
                detail_btn.setCursor(Qt.PointingHandCursor)
                detail_btn.setFixedSize(60, 30)
                detail_btn.setStyleSheet("""
                    QPushButton {
                        background: #EEF2FF;
                        border: 1px solid #C7D2FE;
                        border-radius: 4px;
                        color: #4F46E5;
                        font-size: 12px;
                    }
                    QPushButton:hover {
                        background: #E0E7FF;
                        border-color: #A5B4FC;
                    }
                """)
                
                enroll_btn = QPushButton("选课")
                enroll_btn.setCursor(Qt.PointingHandCursor)
                enroll_btn.setFixedSize(60, 30)
                enroll_btn.setStyleSheet("""
                    QPushButton {
                        background: #10B981;
                        border: none;
                        border-radius: 4px;
                        color: white;
                        font-size: 12px;
                    }
                    QPushButton:hover {
                        background: #059669;
                    }
                """)
                
                widget_layout.addWidget(detail_btn)
                widget_layout.addWidget(enroll_btn)
                
                self.table.setCellWidget(row_idx, 5, widget)
            
            cursor.close()
            connection.close()
            
            # 调整列宽
            self.table.resizeColumnsToContents()
            
        except Exception as e:
            print(f"[ERROR] 加载课程失败: {str(e)}")
            import traceback
            traceback.print_exc()
        finally:
            if connection:
                connection.close()