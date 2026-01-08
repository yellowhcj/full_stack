from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                              QFrame, QPushButton, QLineEdit, QTableWidget,
                              QTableWidgetItem, QHeaderView, QMessageBox, QButtonGroup)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont, QColor
import psycopg2
from config.database import DatabaseConfig


class CoursesPage(QWidget):
    """课程选择页面"""
    
    # 信号：当选课状态改变时发送
    courses_changed = Signal()

    def __init__(self, user_id=None):
        super().__init__()
        self.user_id = user_id if user_id else 1
        self.current_filter_type = "全部"
        self.current_search_text = ""
        self.enrolled_ids = set()
        
        self.setup_ui()
        self.load_data()
    
    def setup_ui(self):
        """初始化 UI 界面"""
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(24, 24, 24, 24)
        self.layout.setSpacing(20)
        
        # 1. 顶部标题和搜索
        header_layout = QHBoxLayout()
        title_label = QLabel("📚 课程选择")
        title_label.setFont(QFont("Segoe UI", 20, QFont.Bold))
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("搜索课程名称或教师...")
        self.search_input.setFixedWidth(250)
        self.search_input.setStyleSheet("padding: 8px; border: 1px solid #ccc; border-radius: 5px;")
        self.search_input.textChanged.connect(self.on_search_changed)
        header_layout.addWidget(self.search_input)
        
        self.layout.addLayout(header_layout)
        
        # 2. 筛选按钮组
        filter_layout = QHBoxLayout()
        self.filter_group = QButtonGroup(self)
        self.filter_group.setExclusive(True)
        
        filters = ["全部", "专业课", "选修课", "体育课", "已选"]
        
        for i, text in enumerate(filters):
            btn = QPushButton(text)
            btn.setCheckable(True)
            btn.setChecked(i == 0)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    background: #F1F5F9; border: none; border-radius: 15px;
                    padding: 8px 16px; color: #64748B;
                }
                QPushButton:checked {
                    background: #4F46E5; color: white;
                }
            """)
            self.filter_group.addButton(btn)
            btn.clicked.connect(lambda checked, t=text: self.on_filter_clicked(t))
            filter_layout.addWidget(btn)
            
        filter_layout.addStretch()
        self.layout.addLayout(filter_layout)
        
        # 3. 课程表格
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["ID", "课程名称", "类型", "教师", "学分", "时间地点", "操作"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(True)
        self.table.setStyleSheet("QTableWidget { border: none; } QHeaderView::section { background: #F8FAFC; border: none; padding: 10px; }")
        
        self.layout.addWidget(self.table)

    def on_filter_clicked(self, filter_text):
        self.current_filter_type = filter_text
        self.load_data()

    def on_search_changed(self, text):
        self.current_search_text = text.lower()
        self.load_data()

    def load_data(self):
        """加载课程数据"""
        try:
            conn = psycopg2.connect(**DatabaseConfig.get_connection_params())
            cursor = conn.cursor()
            
            # 获取已选课程ID
            cursor.execute("SELECT course_id FROM enrollments WHERE student_id = %s", (self.user_id,))
            self.enrolled_ids = {row[0] for row in cursor.fetchall()}
            
            # 构建查询
            sql = "SELECT id, name, course_type, instructor, credits, schedule, location, current_students, max_students FROM courses WHERE 1=1"
            params = []
            
            if self.current_filter_type == "已选":
                if not self.enrolled_ids:
                    sql += " AND 1=0"
                else:
                    placeholders = ','.join(['%s'] * len(self.enrolled_ids))
                    sql += f" AND id IN ({placeholders})"
                    params.extend(list(self.enrolled_ids))
            elif self.current_filter_type != "全部":
                sql += " AND course_type = %s"
                params.append(self.current_filter_type)
            
            if self.current_search_text:
                sql += " AND (LOWER(name) LIKE %s OR LOWER(instructor) LIKE %s)"
                search_param = f"%{self.current_search_text}%"
                params.extend([search_param, search_param])
                
            sql += " ORDER BY id"
            
            cursor.execute(sql, tuple(params))
            rows = cursor.fetchall()
            self.update_table(rows)
            
            cursor.close()
            conn.close()
        except Exception as e:
            print(f"加载课程数据失败: {e}")

    def update_table(self, rows):
        """更新表格显示"""
        self.table.setRowCount(len(rows))
        for r, row in enumerate(rows):
            course_id, name, c_type, teacher, credit, schedule, loc, curr, max_s = row
            
            self.table.setItem(r, 0, QTableWidgetItem(str(course_id)))
            self.table.setItem(r, 1, QTableWidgetItem(name))
            self.table.setItem(r, 2, QTableWidgetItem(c_type))
            self.table.setItem(r, 3, QTableWidgetItem(teacher))
            self.table.setItem(r, 4, QTableWidgetItem(str(credit)))
            self.table.setItem(r, 5, QTableWidgetItem(f"{schedule}\n{loc}"))
            
            # 按钮区域
            btn_widget = QWidget()
            btn_layout = QHBoxLayout(btn_widget)
            btn_layout.setContentsMargins(5, 5, 5, 5)
            
            action_btn = QPushButton()
            is_enrolled = course_id in self.enrolled_ids
            
            if is_enrolled:
                action_btn.setText("退课")
                action_btn.setStyleSheet("background: #EF4444; color: white; border-radius: 4px; padding: 5px;")
                action_btn.clicked.connect(lambda checked, cid=course_id: self.drop_course(cid))
            else:
                if curr >= max_s:
                    action_btn.setText("已满")
                    action_btn.setEnabled(False)
                    action_btn.setStyleSheet("background: #CBD5E1; color: white; border-radius: 4px;")
                else:
                    action_btn.setText(f"选课 ({curr}/{max_s})")
                    action_btn.setStyleSheet("background: #10B981; color: white; border-radius: 4px; padding: 5px;")
                    action_btn.clicked.connect(lambda checked, cid=course_id: self.enroll_course(cid))
            
            btn_layout.addWidget(action_btn)
            self.table.setCellWidget(r, 6, btn_widget)
            self.table.setRowHeight(r, 60)

    def check_time_conflict(self, time1, time2):
        """
        判断两个时间字符串是否冲突
        例如: time1 = "周一 1-2节 (08:00-09:40)", time2 = "周一 1-2节 (08:00-09:40)" -> True
        """
        if not time1 or not time2:
            return False
        
        # 基础逻辑：如果两个字符串完全一致，肯定冲突
        if time1 == time2:
            return True
        
        # 高级逻辑：解析星期和节次
        # 假设格式为 "周一 1-2节 (08:00-09:40)"
        try:
            # 提取星期部分
            day1 = time1.split(' ')[0]
            day2 = time2.split(' ')[0]
            
            if day1 != day2:
                return False # 不在同一天，不冲突
                
            # 提取节次，例如从 "1-2节 (08:00-09:40)" 提取出 [1, 2]
            def get_periods(t_str):
                # 找到括号前的部分，如 "1-2节"
                period_part = t_str.split(' ')[1].replace('节', '')
                start, end = map(int, period_part.split('-'))
                return set(range(start, end + 1))
                
            p1 = get_periods(time1)
            p2 = get_periods(time2)
            
            # 判断两个集合是否有交集
            return not p1.isdisjoint(p2)
        except Exception as e:
            print(f"时间解析错误: {e}")
            # 如果解析失败，回退到简单的包含性判断
            return time1 in time2 or time2 in time1

    def enroll_course(self, course_id):
        try:
            conn = psycopg2.connect(**DatabaseConfig.get_connection_params())
            cur = conn.cursor()
            
            # --- 第一步：获取目标课程的信息 ---
            cur.execute("SELECT name, schedule, credits FROM courses WHERE id = %s", (course_id,))
            target_course = cur.fetchone()
            if not target_course:
                return
            target_name, target_schedule, target_credits = target_course

            # --- 第二步：获取该学生已选的所有课程时间 ---
            cur.execute("""
                SELECT c.name, c.schedule 
                FROM enrollments e
                JOIN courses c ON e.course_id = c.id
                WHERE e.student_id = %s
            """, (self.user_id,))
            
            enrolled_courses = cur.fetchall()

            # --- 第三步：比对时间冲突 ---
            for enrolled_name, enrolled_schedule in enrolled_courses:
                if self.check_time_conflict(target_schedule, enrolled_schedule):
                    QMessageBox.warning(
                        self, 
                        "选课冲突", 
                        f"课程【{target_name}】与已选课程【{enrolled_name}】时间冲突！\n"
                        f"冲突时间: {enrolled_schedule}"
                    )
                    cur.close()
                    conn.close()
                    return # 阻止后续选课操作

            # --- 第四步：计算总学分，判断是否超过上限 ---
            MAX_CREDITS = 40
            cur.execute("""
                SELECT SUM(c.credits)
                FROM enrollments e
                JOIN courses c ON e.course_id = c.id
                WHERE e.student_id = %s
            """, (self.user_id,))
            total_credits = cur.fetchone()[0] or 0
            
            if total_credits + target_credits > MAX_CREDITS:
                QMessageBox.warning(
                    self,
                    "学分超限",
                    f"选修【{target_name}】后总学分将达{total_credits + target_credits}，超过上限{MAX_CREDITS}学分！"
                )
                cur.close()
                conn.close()
                return # 阻止后续选课操作

            # 检查容量
            cur.execute("SELECT current_students, max_students FROM courses WHERE id=%s", (course_id,))
            res = cur.fetchone()
            if not res: return
            curr, max_s = res
            
            if curr >= max_s:
                QMessageBox.warning(self, "失败", "课程已满！")
                return

            cur.execute("INSERT INTO enrollments (student_id, course_id, semester) VALUES (%s, %s, '2024春季')",
                        (self.user_id, course_id))
            cur.execute("UPDATE courses SET current_students = current_students + 1 WHERE id=%s", (course_id,))
            
            conn.commit()
            cur.close()
            conn.close()
            
            QMessageBox.information(self, "成功", "选课成功！")
            self.load_data()
            self.courses_changed.emit()
            
        except Exception as e:
            if "unique constraint" in str(e).lower():
                QMessageBox.warning(self, "提示", "你已经选过这门课了")
            else:
                QMessageBox.critical(self, "错误", f"选课失败: {e}")

    def drop_course(self, course_id):
        reply = QMessageBox.question(self, "确认", "确定要退掉这门课吗？", QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.No:
            return
            
        try:
            conn = psycopg2.connect(**DatabaseConfig.get_connection_params())
            cur = conn.cursor()
            
            cur.execute("DELETE FROM enrollments WHERE student_id=%s AND course_id=%s", (self.user_id, course_id))
            cur.execute("UPDATE courses SET current_students = current_students - 1 WHERE id=%s", (course_id,))
            
            conn.commit()
            cur.close()
            conn.close()
            
            self.load_data()
            self.courses_changed.emit()
            
        except Exception as e:
            QMessageBox.critical(self, "错误", f"退课失败: {e}")