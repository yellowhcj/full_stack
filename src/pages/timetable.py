from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                              QTableWidget, QTableWidgetItem, QHeaderView, QFrame)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QColor
import psycopg2
from config.database import DatabaseConfig

class TimetablePage(QWidget):
    """我的课表页面"""
    
    def __init__(self, user_id=None):
        super().__init__()
        self.user_id = user_id if user_id else 1
        self.setup_ui()
        self.load_timetable()
        
    def setup_ui(self):
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(24, 24, 24, 24)
        
        # 标题
        title = QLabel("📅 我的课表")
        title.setFont(QFont("Segoe UI", 20, QFont.Bold))
        self.layout.addWidget(title)
        
        # 课表控件
        self.table = QTableWidget()
        self.table.setRowCount(6) # 每天6大节课：1-2, 3-4, 5-6, 7-8, 9-10, 11-12
        self.table.setColumnCount(5) # 周一到周五
        
        days = ["周一", "周二", "周三", "周四", "周五"]
        periods = ["1-2节\n08:00-09:40", "3-4节\n10:00-11:40", "5-6节\n14:00-15:40", 
                   "7-8节\n16:00-17:40", "9-10节\n19:00-20:40", "11-12节\n21:00-22:40"]
        
        self.table.setHorizontalHeaderLabels(days)
        self.table.setVerticalHeaderLabels(periods)
        
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.verticalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionMode(QTableWidget.NoSelection)
        
        # 样式
        self.table.setStyleSheet("""
            QTableWidget {
                background: white; border: 1px solid #E2E8F0; gridline-color: #E2E8F0;
            }
            QHeaderView::section {
                background: #F1F5F9; border: none; padding: 5px; font-weight: bold; color: #475569;
            }
            QTableCornerButton::section { background: #F1F5F9; }
        """)
        
        self.layout.addWidget(self.table)
        
    def load_timetable(self):
        self.table.clearContents()
        self.table.clearSpans()  # 清除所有合并单元格
        
        try:
            conn = psycopg2.connect(**DatabaseConfig.get_connection_params())
            cur = conn.cursor()
            
            # 联表查询已选课程
            cur.execute("""
                SELECT c.name, c.schedule, c.location, c.instructor, c.course_type
                FROM enrollments e
                JOIN courses c ON e.course_id = c.id
                WHERE e.student_id = %s
            """, (self.user_id,))
            
            courses = cur.fetchall()
            
            colors = {
                '专业课': '#E0E7FF', # 蓝
                '选修课': '#DCFCE7', # 绿
                '体育课': '#FEF3C7', # 黄
                '其他': '#F3F4F6'
            }
            
            # 存储课程信息的字典，键为(行,列)，值为课程信息
            course_placements = {}
            
            for name, schedule, loc, teacher, c_type in courses:
                # 解析星期
                col = -1
                if "周一" in schedule: col = 0
                elif "周二" in schedule: col = 1
                elif "周三" in schedule: col = 2
                elif "周四" in schedule: col = 3
                elif "周五" in schedule: col = 4
                
                if col == -1:
                    continue
                
                # 先处理长时间课程
                row = -1
                row_span = 1
                
                if "1-4节" in schedule:
                    row = 0  # 从1-2节开始
                    row_span = 2  # 合并1-2和3-4两行
                elif "5-8节" in schedule:
                    row = 2  # 从5-6节开始
                    row_span = 2  # 合并5-6和7-8两行
                elif "1-2节" in schedule:
                    row = 0
                elif "3-4节" in schedule:
                    row = 1
                elif "5-6节" in schedule:
                    row = 2
                elif "7-8节" in schedule:
                    row = 3
                elif "9-10节" in schedule:
                    row = 4
                elif "11-12节" in schedule:
                    row = 5
                else:
                    continue
                
                if row != -1:
                    # 检查是否有时间冲突（长时间课程可能会占用多个时间段）
                    conflict = False
                    if row_span > 1:
                        # 检查长时间课程占用的所有行
                        for r in range(row, row + row_span):
                            if (r, col) in course_placements:
                                # 如果已有课程，跳过这个长时间课程
                                conflict = True
                                break
                    
                    if not conflict:
                        content = f"{name}\n@{loc}\n{teacher}"
                        item = QTableWidgetItem(content)
                        item.setTextAlignment(Qt.AlignCenter)
                        item.setBackground(QColor(colors.get(c_type, '#F3F4F6')))
                        item.setFont(QFont("Segoe UI", 10))
                        
                        # 设置单元格
                        self.table.setItem(row, col, item)
                        
                        # 如果需要合并单元格（长时间课程）
                        if row_span > 1:
                            self.table.setSpan(row, col, row_span, 1)
                            
                            # 长时间课程占据多行，需要标记这些位置已被占用
                            for r in range(row, row + row_span):
                                course_placements[(r, col)] = name
                        else:
                            # 单节课程只占用一行
                            course_placements[(row, col)] = name
            
            # 调整行高，让长时间课程显示更好
            for i in range(self.table.rowCount()):
                if i % 2 == 0:  # 偶数行（第一行开始的行组）设置较高
                    self.table.setRowHeight(i, 120)
                else:
                    self.table.setRowHeight(i, 80)
            
            cur.close()
            conn.close()
            
        except Exception as e:
            print(f"加载课表失败: {e}")