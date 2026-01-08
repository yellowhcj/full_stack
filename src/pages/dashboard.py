from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                              QFrame, QGridLayout, QScrollArea, QGraphicsDropShadowEffect)
from PySide6.QtCore import Qt, QSize, QPropertyAnimation, QEasingCurve, QTimer
from PySide6.QtGui import QFont, QColor, QLinearGradient, QPainter, QBrush, QPalette
import psycopg2
from datetime import datetime
from config.database import DatabaseConfig

class AnimatedCard(QFrame):
    """带悬停动画的卡片基类"""
    def __init__(self):
        super().__init__()
        self.setup_animation()
        
    def setup_animation(self):
        self.animation = QPropertyAnimation(self, b"geometry")
        self.animation.setDuration(200)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)
        
    def enterEvent(self, event):
        self.animation.stop()
        self.animation.setStartValue(self.geometry())
        self.animation.setEndValue(self.geometry().adjusted(-2, -2, 4, 4))
        self.animation.start()
        super().enterEvent(event)
        
    def leaveEvent(self, event):
        self.animation.stop()
        self.animation.setStartValue(self.geometry())
        self.animation.setEndValue(self.geometry().adjusted(2, 2, -4, -4))
        self.animation.start()
        super().leaveEvent(event)

class StatCard(AnimatedCard):
    """精美的统计卡片"""
    def __init__(self, title, value, icon, color_hex):
        super().__init__()
        self.color_hex = color_hex
        self.setFixedSize(240, 150)
        self.setObjectName("statCard")
        
        # 添加阴影效果
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 30))
        shadow.setOffset(0, 4)
        self.setGraphicsEffect(shadow)
        
        self.setup_gradient()
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # 顶部图标和标题
        header = QHBoxLayout()
        icon_container = QFrame()
        icon_container.setFixedSize(48, 48)
        icon_container.setStyleSheet(f"""
            background: qradialgradient(
                cx: 0.5, cy: 0.5,
                radius: 0.7,
                fx: 0.5, fy: 0.5,
                stop: 0 {color_hex}20,
                stop: 1 {color_hex}00
            );
            border-radius: 24px;
        """)
        
        icon_layout = QVBoxLayout(icon_container)
        icon_lbl = QLabel(icon)
        icon_lbl.setFont(QFont("Segoe UI Emoji", 20))
        icon_lbl.setAlignment(Qt.AlignCenter)
        icon_layout.addWidget(icon_lbl)
        
        title_lbl = QLabel(title)
        title_lbl.setStyleSheet(f"""
            color: #475569;
            font-size: 13px;
            font-weight: 500;
            letter-spacing: 0.5px;
            text-transform: uppercase;
        """)
        
        header.addWidget(icon_container)
        header.addSpacing(15)
        header.addWidget(title_lbl)
        header.addStretch()
        
        # 数值显示
        self.value_lbl = QLabel(str(value))
        self.value_lbl.setStyleSheet(f"""
            color: {color_hex};
            font-size: 36px;
            font-weight: 700;
            margin-top: 10px;
            letter-spacing: -0.5px;
        """)
        
        # 装饰线
        line = QFrame()
        line.setFixedHeight(3)
        line.setStyleSheet(f"""
            background: qlineargradient(
                x1:0, y1:0, x2:1, y2:0,
                stop:0 {color_hex}40,
                stop:0.5 {color_hex},
                stop:1 {color_hex}40
            );
            border-radius: 1.5px;
            margin: 8px 0;
        """)
        
        layout.addLayout(header)
        layout.addWidget(self.value_lbl)
        layout.addWidget(line)
        layout.addStretch()
        
    def setup_gradient(self):
        self.setStyleSheet(f"""
            QFrame#statCard {{
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:1,
                    stop:0 white,
                    stop:1 {self.color_hex}08
                );
                border-radius: 16px;
                border: 2px solid {self.color_hex}15;
            }}
            QLabel {{ 
                border: none; 
                background: transparent;
            }}
        """)

class DashboardPage(QWidget):
    """现代化仪表盘页面"""
    
    def __init__(self, user_id=None):
        super().__init__()
        self.user_id = user_id if user_id else 1
        self.setup_ui()
        self.refresh_data()
        
        # 添加定时刷新
        self.timer = QTimer()
        self.timer.timeout.connect(self.refresh_data)
        self.timer.start(60000)  # 每分钟刷新一次
        
    def setup_ui(self):
        # 设置主背景
        self.setAutoFillBackground(True)
        palette = self.palette()
        gradient = QLinearGradient(0, 0, 0, self.height())
        gradient.setColorAt(0, QColor("#F8FAFC"))
        gradient.setColorAt(1, QColor("#F1F5F9"))
        palette.setBrush(QPalette.Window, QBrush(gradient))
        self.setPalette(palette)
        
        # 主滚动区域 - 确保整个页面可以滚动
        main_scroll = QScrollArea()
        main_scroll.setWidgetResizable(True)
        main_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        main_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        main_scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
            QScrollBar:vertical {
                background: #F1F5F9;
                width: 8px;
                border-radius: 4px;
            }
            QScrollBar::handle:vertical {
                background: #CBD5E1;
                border-radius: 4px;
                min-height: 30px;
            }
            QScrollBar::handle:vertical:hover {
                background: #94A3B8;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        
        # 主内容容器
        main_widget = QWidget()
        main_widget.setStyleSheet("background: transparent;")
        self.main_layout = QVBoxLayout(main_widget)
        self.main_layout.setContentsMargins(40, 40, 40, 40)
        self.main_layout.setSpacing(30)
        
        main_scroll.setWidget(main_widget)
        
        # 设置DashboardPage的布局
        page_layout = QVBoxLayout(self)
        page_layout.setContentsMargins(0, 0, 0, 0)
        page_layout.addWidget(main_scroll)

        # 1. 顶部欢迎区域
        welcome_layout = QVBoxLayout()
        
        # 欢迎卡片
        welcome_card = QFrame()
        welcome_card.setObjectName("welcomeCard")
        welcome_card.setStyleSheet("""
            QFrame#welcomeCard {
                background: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 #4F46E5,
                    stop:1 #8B5CF6
                );
                border-radius: 20px;
                padding: 30px;
            }
        """)
        
        # 添加阴影
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setColor(QColor("#4F46E5" + "40"))
        shadow.setOffset(0, 8)
        welcome_card.setGraphicsEffect(shadow)
        
        welcome_card_layout = QHBoxLayout(welcome_card)
        
        # 左侧文本
        text_layout = QVBoxLayout()
        self.welcome_label = QLabel("🎓 欢迎回来，同学！")
        self.welcome_label.setFont(QFont("Segoe UI", 28, QFont.Bold))
        self.welcome_label.setStyleSheet("color: white;")
        
        date_str = datetime.now().strftime("%Y年%m月%d日 %A")
        self.date_label = QLabel(f"📅 {date_str} | 开启高效学习的一天")
        self.date_label.setStyleSheet("""
            color: rgba(255, 255, 255, 0.9);
            font-size: 15px;
            margin-top: 8px;
        """)
        
        text_layout.addWidget(self.welcome_label)
        text_layout.addWidget(self.date_label)
        text_layout.addStretch()
        
        # 右侧装饰
        decoration = QLabel("✨")
        decoration.setFont(QFont("Segoe UI Emoji", 60))
        decoration.setStyleSheet("color: rgba(255, 255, 255, 0.2);")
        
        welcome_card_layout.addLayout(text_layout)
        welcome_card_layout.addWidget(decoration)
        
        welcome_layout.addWidget(welcome_card)
        self.main_layout.addLayout(welcome_layout)

        # 2. 统计卡片行
        stats_container = QHBoxLayout()
        stats_container.setSpacing(25)
        
        # 卡片数据
        self.card_courses = StatCard("已选课程", "0", "📚", "#4F46E5")
        self.card_credits = StatCard("当前学分", "0", "💎", "#10B981")
        self.card_gpa = StatCard("平均绩点", "3.8", "🏆", "#F59E0B")
        self.card_rank = StatCard("班级排名", "5/45", "📊", "#8B5CF6")
        
        stats_container.addWidget(self.card_courses)
        stats_container.addWidget(self.card_credits)
        stats_container.addWidget(self.card_gpa)
        stats_container.addWidget(self.card_rank)
        stats_container.addStretch()
        self.main_layout.addLayout(stats_container)

        # 3. 中间内容区
        content_layout = QHBoxLayout()
        content_layout.setSpacing(30)
        
        # 今日课表部分
        timetable_container = QFrame()
        timetable_container.setObjectName("timetableContainer")
        timetable_container.setStyleSheet("""
            QFrame#timetableContainer {
                background: transparent;
                border: none;
            }
        """)
        
        timetable_layout = QVBoxLayout(timetable_container)
        timetable_layout.setSpacing(15)
        
        # 课表标题
        timetable_header = QHBoxLayout()
        tt_title = QLabel("📅 今日课程")
        tt_title.setFont(QFont("Segoe UI", 18, QFont.Bold))
        tt_title.setStyleSheet("color: #1E293B;")
        
        time_indicator = QLabel(f"🕒 {datetime.now().strftime('%H:%M')}")
        time_indicator.setStyleSheet("""
            color: #64748B;
            font-size: 13px;
            padding: 6px 12px;
            background: rgba(100, 116, 139, 0.1);
            border-radius: 12px;
        """)
        
        timetable_header.addWidget(tt_title)
        timetable_header.addStretch()
        timetable_header.addWidget(time_indicator)
        timetable_layout.addLayout(timetable_header)
        
        # 课表卡片（带滚动区域）
        timetable_box = QFrame()
        timetable_box.setObjectName("timetableBox")
        timetable_box.setStyleSheet("""
            QFrame#timetableBox {
                background: white;
                border-radius: 20px;
                border: 2px solid #F1F5F9;
            }
        """)
        
        # 添加阴影
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(25)
        shadow.setColor(QColor(0, 0, 0, 15))
        shadow.setOffset(0, 5)
        timetable_box.setGraphicsEffect(shadow)
        
        # 设置课表布局为垂直布局
        timetable_box_layout = QVBoxLayout(timetable_box)
        timetable_box_layout.setContentsMargins(0, 0, 0, 0)
        
        # 创建滚动区域用于课程列表
        self.course_scroll = QScrollArea()
        self.course_scroll.setWidgetResizable(True)
        self.course_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.course_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.course_scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
            QScrollBar:vertical {
                background: #F1F5F9;
                width: 6px;
                border-radius: 3px;
                margin: 10px 2px 10px 2px;
            }
            QScrollBar::handle:vertical {
                background: #CBD5E1;
                border-radius: 3px;
                min-height: 30px;
            }
            QScrollBar::handle:vertical:hover {
                background: #94A3B8;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        
        # 课程内容容器
        self.course_content = QWidget()
        self.course_content.setStyleSheet("background: transparent;")
        self.course_content_layout = QVBoxLayout(self.course_content)
        self.course_content_layout.setContentsMargins(25, 25, 25, 25)
        self.course_content_layout.setSpacing(12)
        
        # 初始添加一个占位标签（后续会被替换）
        self.empty_course_label = QLabel("加载中...")
        self.empty_course_label.setStyleSheet("color: #94A3B8; font-size: 14px;")
        self.empty_course_label.setAlignment(Qt.AlignCenter)
        self.course_content_layout.addWidget(self.empty_course_label)
        
        self.course_scroll.setWidget(self.course_content)
        timetable_box_layout.addWidget(self.course_scroll)
        
        timetable_layout.addWidget(timetable_box)
        
        # 系统通知部分
        notice_container = QFrame()
        notice_container.setObjectName("noticeContainer")
        notice_container.setStyleSheet("""
            QFrame#noticeContainer {
                background: transparent;
                border: none;
            }
        """)
        
        notice_main_layout = QVBoxLayout(notice_container)
        notice_main_layout.setSpacing(15)
        
        # 通知标题
        nt_title = QLabel("🔔 最新通知")
        nt_title.setFont(QFont("Segoe UI", 18, QFont.Bold))
        nt_title.setStyleSheet("color: #1E293B;")
        notice_main_layout.addWidget(nt_title)
        
        # 通知卡片（带滚动区域）
        notice_box = QFrame()
        notice_box.setObjectName("noticeBox")
        notice_box.setStyleSheet("""
            QFrame#noticeBox {
                background: white;
                border-radius: 20px;
                border: 2px solid #F1F5F9;
            }
        """)
        
        # 添加阴影
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(25)
        shadow.setColor(QColor(0, 0, 0, 15))
        shadow.setOffset(0, 5)
        notice_box.setGraphicsEffect(shadow)
        
        # 设置通知布局
        notice_box_layout = QVBoxLayout(notice_box)
        notice_box_layout.setContentsMargins(0, 0, 0, 0)
        
        # 创建滚动区域用于通知列表
        self.notice_scroll = QScrollArea()
        self.notice_scroll.setWidgetResizable(True)
        self.notice_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.notice_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.notice_scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
            QScrollBar:vertical {
                background: #F1F5F9;
                width: 6px;
                border-radius: 3px;
                margin: 10px 2px 10px 2px;
            }
            QScrollBar::handle:vertical {
                background: #CBD5E1;
                border-radius: 3px;
                min-height: 30px;
            }
            QScrollBar::handle:vertical:hover {
                background: #94A3B8;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        
        # 通知内容容器
        self.notice_content = QWidget()
        self.notice_content.setStyleSheet("background: transparent;")
        self.notice_content_layout = QVBoxLayout(self.notice_content)
        self.notice_content_layout.setContentsMargins(25, 25, 25, 25)
        self.notice_content_layout.setSpacing(20)
        
        # 通知条目
        notices = [
            {
                "icon": "🎯",
                "title": "选课系统开放通知",
                "desc": "下学期选课系统将于本周五上午10:00正式开放，请各位同学提前做好准备，规划好自己的课程选择。",
                "time": "10:00",
                "color": "#3B82F6"
            },
            {
                "icon": "📚",
                "title": "图书馆开放时间调整",
                "desc": "为满足同学们的学习需求，图书馆开放时间从即日起延长至晚上22:00，周末照常开放。",
                "time": "昨天",
                "color": "#10B981"
            },
            {
                "icon": "📝",
                "title": "期末考试安排预告",
                "desc": "本学期期末考试时间表已初步制定，具体安排将于下周公布，请同学们提前做好复习准备。",
                "time": "2天前",
                "color": "#F59E0B"
            },
            {
                "icon": "🏆",
                "title": "学科竞赛获奖喜报",
                "desc": "我校学生在刚刚结束的全国大学生程序设计竞赛中获得一等奖2项，二等奖5项，三等奖8项，创历史最好成绩。",
                "time": "3天前",
                "color": "#8B5CF6"
            },
            {
                "icon": "🎨",
                "title": "校园艺术节活动通知",
                "desc": "一年一度的校园艺术节将于下月举行，现面向全校师生征集艺术作品和表演节目，欢迎积极参与。",
                "time": "5天前",
                "color": "#EC4899"
            }
        ]
        
        for notice in notices:
            notice_item = self.create_notice_item(**notice)
            self.notice_content_layout.addWidget(notice_item)
            
        self.notice_content_layout.addStretch()
        self.notice_scroll.setWidget(self.notice_content)
        notice_box_layout.addWidget(self.notice_scroll)
        
        notice_main_layout.addWidget(notice_box)
        
        content_layout.addWidget(timetable_container, 3)
        content_layout.addWidget(notice_container, 2)
        self.main_layout.addLayout(content_layout)
        
        self.main_layout.addStretch()

    def create_course_item(self, name, time, loc, instructor, is_current=False):
        """创建单个课程展示条目"""
        item = QFrame()
        item.setObjectName("courseItem")
        item.setStyleSheet(f"""
            QFrame#courseItem {{
                background: {'#F0F9FF' if is_current else '#F8FAFC'};
                border-radius: 15px;
                border: 2px solid {'#3B82F6' if is_current else '#F1F5F9'};
                padding: 0px;
            }}
        """)
        
        layout = QHBoxLayout(item)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(15)
        
        # 状态指示器
        status_indicator = QFrame()
        status_indicator.setFixedSize(6, 60)
        status_indicator.setStyleSheet(f"""
            background: {'#3B82F6' if is_current else '#10B981'};
            border-radius: 3px;
        """)
        
        # 课程信息
        info_layout = QVBoxLayout()
        info_layout.setSpacing(5)
        
        name_lbl = QLabel(name)
        name_lbl.setFont(QFont("Segoe UI", 13, QFont.Bold))
        name_lbl.setStyleSheet("color: #1E293B;")
        
        details = f"⏰ {time}  |  📍 {loc}  |  👨‍🏫 {instructor}"
        detail_lbl = QLabel(details)
        detail_lbl.setStyleSheet("color: #64748B; font-size: 12px;")
        
        info_layout.addWidget(name_lbl)
        info_layout.addWidget(detail_lbl)
        
        # 状态标签
        status_lbl = QLabel("● 进行中" if is_current else "● 待上课")
        status_lbl.setStyleSheet(f"""
            color: {'#3B82F6' if is_current else '#10B981'};
            font-weight: 600;
            font-size: 12px;
            padding: 4px 10px;
            background: rgba({'59, 130, 246' if is_current else '16, 185, 129'}, 0.1);
            border-radius: 10px;
        """)
        
        layout.addWidget(status_indicator)
        layout.addLayout(info_layout, 1)
        layout.addWidget(status_lbl)
        
        return item

    def create_notice_item(self, icon, title, desc, time, color):
        """创建通知条目"""
        item = QFrame()
        item.setObjectName("noticeItem")
        item.setStyleSheet("""
            QFrame#noticeItem {
                background: transparent;
                border: none;
                padding: 0px;
            }
        """)
        
        layout = QHBoxLayout(item)
        layout.setSpacing(15)
        
        # 图标容器
        icon_frame = QFrame()
        icon_frame.setFixedSize(48, 48)
        icon_frame.setStyleSheet(f"""
            background: {color}15;
            border-radius: 12px;
        """)
        
        icon_layout = QVBoxLayout(icon_frame)
        icon_lbl = QLabel(icon)
        icon_lbl.setFont(QFont("Segoe UI Emoji", 20))
        icon_lbl.setAlignment(Qt.AlignCenter)
        icon_layout.addWidget(icon_lbl)
        
        # 文本内容
        text_layout = QVBoxLayout()
        text_layout.setSpacing(4)
        
        title_lbl = QLabel(title)
        title_lbl.setFont(QFont("Segoe UI", 13, QFont.Bold))
        title_lbl.setStyleSheet("color: #1E293B;")
        
        desc_lbl = QLabel(desc)
        desc_lbl.setStyleSheet("color: #64748B; font-size: 12px;")
        desc_lbl.setWordWrap(True)
        
        # 时间标签
        time_lbl = QLabel(time)
        time_lbl.setStyleSheet(f"""
            color: {color};
            font-size: 11px;
            font-weight: 500;
            padding: 2px 8px;
            background: {color}10;
            border-radius: 8px;
        """)
        
        text_layout.addWidget(title_lbl)
        text_layout.addWidget(desc_lbl)
        text_layout.addWidget(time_lbl)
        
        layout.addWidget(icon_frame)
        layout.addLayout(text_layout, 1)
        
        return item

    def refresh_data(self):
        """核心同步逻辑：从数据库刷新选课数据"""
        try:
            conn = psycopg2.connect(**DatabaseConfig.get_connection_params())
            cur = conn.cursor()
            
            # 1. 查询课程总数和总学分
            cur.execute("""
                SELECT COUNT(*), COALESCE(SUM(c.credits), 0)
                FROM enrollments e
                JOIN courses c ON e.course_id = c.id
                WHERE e.student_id = %s
            """, (self.user_id,))
            
            count, credits = cur.fetchone()
            self.card_courses.value_lbl.setText(str(count))
            self.card_credits.value_lbl.setText(str(credits))
            
            # 2. 查询今日课程
            weekdays = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
            today_str = weekdays[datetime.now().weekday()]
            current_hour = datetime.now().hour
            
            cur.execute("""
                SELECT c.name, c.schedule, c.location, c.instructor
                FROM enrollments e
                JOIN courses c ON e.course_id = c.id
                WHERE e.student_id = %s AND c.schedule LIKE %s
                ORDER BY 
                    CASE 
                        WHEN c.schedule ~ '上午' THEN 1
                        WHEN c.schedule ~ '下午' THEN 2
                        WHEN c.schedule ~ '晚上' THEN 3
                        ELSE 4
                    END
            """, (self.user_id, f'%{today_str}%'))
            
            # 清除旧列表
            while self.course_content_layout.count():
                child = self.course_content_layout.takeAt(0)
                if child.widget():
                    child.widget().deleteLater()
            
            today_courses = cur.fetchall()
            if not today_courses:
                # 添加空状态
                empty_state = QFrame()
                empty_state.setStyleSheet("background: transparent;")
                empty_layout = QVBoxLayout(empty_state)
                empty_layout.setAlignment(Qt.AlignCenter)
                empty_layout.setContentsMargins(0, 0, 0, 0)
                
                emoji = QLabel("☕")
                emoji.setFont(QFont("Segoe UI Emoji", 48))
                emoji.setAlignment(Qt.AlignCenter)
                
                message = QLabel("今天没有课程安排")
                message.setStyleSheet("""
                    color: #94A3B8;
                    font-size: 16px;
                    font-weight: 500;
                    margin-top: 10px;
                """)
                message.setAlignment(Qt.AlignCenter)
                
                sub_message = QLabel("好好享受自由学习的时间吧！")
                sub_message.setStyleSheet("color: #CBD5E1; font-size: 13px;")
                sub_message.setAlignment(Qt.AlignCenter)
                
                empty_layout.addStretch()
                empty_layout.addWidget(emoji)
                empty_layout.addWidget(message)
                empty_layout.addWidget(sub_message)
                empty_layout.addStretch()
                
                self.course_content_layout.addWidget(empty_state)
            else:
                # 添加标题
                count_label = QLabel(f"共 {len(today_courses)} 门课程")
                count_label.setStyleSheet("""
                    color: #64748B;
                    font-size: 13px;
                    font-weight: 500;
                    margin-bottom: 5px;
                """)
                self.course_content_layout.addWidget(count_label)
                
                # 添加课程项
                for name, sched, loc, teacher in today_courses:
                    # 简单判断是否是当前课程（根据时间）
                    is_current = False
                    if "08:" in sched and current_hour >= 8 and current_hour < 10:
                        is_current = True
                    elif "10:" in sched and current_hour >= 10 and current_hour < 12:
                        is_current = True
                    elif "14:" in sched and current_hour >= 14 and current_hour < 16:
                        is_current = True
                    elif "16:" in sched and current_hour >= 16 and current_hour < 18:
                        is_current = True
                    elif "19:" in sched and current_hour >= 19 and current_hour < 21:
                        is_current = True
                    
                    course_item = self.create_course_item(name, sched, loc, teacher, is_current)
                    self.course_content_layout.addWidget(course_item)
                
                # 添加底部间距
                self.course_content_layout.addStretch()
            
            cur.close()
            conn.close()
            
            # 更新欢迎文本
            hour = datetime.now().hour
            if 5 <= hour < 12:
                greeting = "🌅 早上好，同学！"
            elif 12 <= hour < 18:
                greeting = "☀️ 下午好，同学！"
            else:
                greeting = "🌙 晚上好，同学！"
            
            self.welcome_label.setText(greeting)
            
        except Exception as e:
            print(f"仪表盘数据同步失败: {e}")
            
            # 清除旧列表
            while self.course_content_layout.count():
                child = self.course_content_layout.takeAt(0)
                if child.widget():
                    child.widget().deleteLater()
                    
            # 显示错误状态
            error_state = QFrame()
            error_state.setStyleSheet("background: transparent;")
            error_layout = QVBoxLayout(error_state)
            error_layout.setAlignment(Qt.AlignCenter)
            error_layout.setContentsMargins(0, 50, 0, 50)
            
            emoji = QLabel("⚠️")
            emoji.setFont(QFont("Segoe UI Emoji", 48))
            emoji.setAlignment(Qt.AlignCenter)
            
            message = QLabel("数据加载失败")
            message.setStyleSheet("""
                color: #EF4444;
                font-size: 16px;
                font-weight: 500;
                margin-top: 10px;
            """)
            message.setAlignment(Qt.AlignCenter)
            
            sub_message = QLabel("请检查网络连接后重试")
            sub_message.setStyleSheet("color: #FCA5A5; font-size: 13px;")
            sub_message.setAlignment(Qt.AlignCenter)
            
            error_layout.addStretch()
            error_layout.addWidget(emoji)
            error_layout.addWidget(message)
            error_layout.addWidget(sub_message)
            error_layout.addStretch()
            
            self.course_content_layout.addWidget(error_state)

    def cleanup(self):
        """清理资源"""
        if hasattr(self, 'timer'):
            self.timer.stop()