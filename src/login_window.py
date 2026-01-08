from PySide6.QtWidgets import (QDialog, QVBoxLayout, QLabel, QLineEdit, 
                              QPushButton, QFormLayout, QMessageBox, QHBoxLayout, 
                              QWidget, QFrame, QGraphicsDropShadowEffect, QCheckBox)
from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve, QSize
from PySide6.QtGui import QFont, QColor, QIcon, QPixmap, QFontDatabase
import time
import psycopg2
from config.database import DatabaseConfig
import hashlib


class GradientButton(QPushButton):
    """渐变效果按钮"""
    def __init__(self, text, primary_color="#4F46E5", secondary_color="#7C3AED"):
        super().__init__(text)
        self.primary_color = primary_color
        self.secondary_color = secondary_color
        self.setup_ui()
        
    def setup_ui(self):
        self.setCursor(Qt.PointingHandCursor)
        self.setMinimumHeight(45)
        self.setFont(QFont("Segoe UI", 11, QFont.Medium))
        
        # 设置渐变样式
        self.setStyleSheet(f"""
            QPushButton {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                      stop:0 {self.primary_color}, stop:1 {self.secondary_color});
                color: white;
                border: none;
                border-radius: 8px;
                padding: 12px 24px;
                font-weight: 500;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                      stop:0 {self.secondary_color}, stop:1 {self.primary_color});
                box-shadow: 0 4px 12px rgba(79, 70, 229, 0.4);
            }}
            QPushButton:pressed {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                      stop:0 #4338CA, stop:1 #6D28D9);
                padding: 11px 23px;
            }}
            QPushButton:disabled {{
                background: #CBD5E1;
                color: #64748B;
            }}
        """)


class ModernInput(QFrame):
    """现代化输入框组件"""
    def __init__(self, placeholder, icon=None, is_password=False):
        super().__init__()
        self.placeholder = placeholder
        self.is_password = is_password
        self.is_focused = False
        
        self.setup_ui(icon)
        
    def setup_ui(self, icon):
        self.setFixedHeight(55)
        self.setObjectName("inputFrame")
        
        # 主布局
        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 8, 16, 8)
        layout.setSpacing(12)
        
        # 图标
        if icon:
            icon_label = QLabel()
            icon_label.setFixedSize(20, 20)
            icon_label.setPixmap(QIcon(icon).pixmap(20, 20))
            icon_label.setStyleSheet("color: #94A3B8;")
            layout.addWidget(icon_label)
        
        # 输入框
        self.line_edit = QLineEdit()
        self.line_edit.setPlaceholderText(self.placeholder)
        self.line_edit.setStyleSheet("""
            QLineEdit {
                border: none;
                background: transparent;
                font-size: 14px;
                color: #1E293B;
                padding: 0;
                font-family: 'Segoe UI', 'Microsoft YaHei', sans-serif;
            }
            QLineEdit:focus {
                border: none;
                outline: none;
            }
        """)
        
        if self.is_password:
            self.line_edit.setEchoMode(QLineEdit.Password)
            
            # 显示/隐藏密码按钮
            self.toggle_password = QPushButton()
            self.toggle_password.setFixedSize(24, 24)
            self.toggle_password.setCursor(Qt.PointingHandCursor)
            self.toggle_password.setStyleSheet("""
                QPushButton {
                    background: transparent;
                    border: none;
                    color: #94A3B8;
                }
                QPushButton:hover {
                    color: #64748B;
                }
            """)
            
            # 使用emoji作为图标
            self.toggle_password.setText("👁")
            self.toggle_password.clicked.connect(self.toggle_password_visibility)
            layout.addWidget(self.line_edit)
            layout.addWidget(self.toggle_password)
        else:
            layout.addWidget(self.line_edit)
        
        # 设置整体样式
        self.setStyleSheet("""
            #inputFrame {
                background: white;
                border: 2px solid #E2E8F0;
                border-radius: 8px;
            }
            #inputFrame:hover {
                border-color: #CBD5E1;
            }
        """)
        
    def toggle_password_visibility(self):
        if self.line_edit.echoMode() == QLineEdit.Password:
            self.line_edit.setEchoMode(QLineEdit.Normal)
            self.toggle_password.setText("👁‍🗨")
        else:
            self.line_edit.setEchoMode(QLineEdit.Password)
            self.toggle_password.setText("👁")
    
    def text(self):
        return self.line_edit.text().strip()
    
    def setText(self, text):
        self.line_edit.setText(text)
    
    def clear(self):
        self.line_edit.clear()
    
    def setFocus(self):
        self.line_edit.setFocus()


class LoginWindow(QDialog):
    """登录窗口类"""
    
    def validate_user(self, username, password):
        """验证用户凭证"""
        try:
            # 使用新的连接方法
            connection = psycopg2.connect(**DatabaseConfig.get_connection_params())
            cursor = connection.cursor()
            
            # 查询用户信息（包含profiles表）
            cursor.execute('''
                SELECT u.id, u.username, u.role, u.email,
                       p.student_id, p.full_name, p.department, p.major
                FROM users u
                LEFT JOIN profiles p ON u.id = p.user_id
                WHERE u.username = %s AND u.password_hash = %s
            ''', (username, password))
            user = cursor.fetchone()
            
            cursor.close()
            connection.close()
            
            if user:
                # 保存登录信息
                if self.remember_me.isChecked():
                    self.save_credentials(username, password)
                
                # 登录成功
                self.user_data = {
                    'id': user[0],
                    'username': user[1],
                    'role': user[2],
                    'email': user[3],
                    'student_id': user[4] if user[4] else '',
                    'full_name': user[5] if user[5] else username,
                    'department': user[6] if user[6] else '',
                    'major': user[7] if user[7] else ''
                }
                
                # 保存到全局变量或配置文件
                self.save_user_session(self.user_data)
                self.accept()
                return True
            else:
                self.show_error_message("用户名或密码错误！")
                self.shake_input(self.password_input)
                return False
                
        except psycopg2.OperationalError as e:
            print(f"数据库连接错误: {e}")
            self.show_error_message("无法连接到数据库服务器")
            return False
        except Exception as e:
            print(f"登录验证错误: {e}")
            self.show_error_message("登录过程中发生错误")
            return False
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("智慧课程管理系统 - 登录")
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setup_ui()
        self.center_window()
        
    def center_window(self):
        """居中显示窗口"""
        screen = self.screen().availableGeometry()
        self.resize(450, 700)
        self.move(
            (screen.width() - self.width()) // 2,
            (screen.height() - self.height()) // 2
        )
        
    def setup_ui(self):
        """设置现代化用户界面"""
        # 主容器
        container = QWidget(self)
        container.setObjectName("mainContainer")
        container.setFixedSize(450, 700)
        
        # 背景渐变
        self.setStyleSheet("""
            QDialog {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #667eea, stop:1 #764ba2);
            }
            #mainContainer {
                background: white;
                border-radius: 20px;
            }
        """)
        
        # 创建阴影效果
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setColor(QColor(0, 0, 0, 60))
        shadow.setOffset(0, 10)
        container.setGraphicsEffect(shadow)
        
        # 主布局
        main_layout = QVBoxLayout(container)
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(40, 50, 40, 40)
        
        # 关闭按钮
        close_btn = QPushButton("×")
        close_btn.setFixedSize(30, 30)
        close_btn.clicked.connect(self.close)
        close_btn.setStyleSheet("""
            QPushButton {
                background: #F1F5F9;
                border: none;
                border-radius: 15px;
                font-size: 18px;
                font-weight: bold;
                color: #64748B;
            }
            QPushButton:hover {
                background: #E2E8F0;
                color: #475569;
            }
        """)
        
        close_layout = QHBoxLayout()
        close_layout.addStretch()
        close_layout.addWidget(close_btn)
        main_layout.addLayout(close_layout)
        
        # 图标和标题
        header_layout = QVBoxLayout()
        header_layout.setAlignment(Qt.AlignCenter)
        header_layout.setSpacing(20)
        
        # 图标
        icon_label = QLabel("🎓")
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setFont(QFont("Segoe UI", 48))
        
        # 标题
        title_label = QLabel("智慧课程管理系统")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setFont(QFont("Segoe UI", 22, QFont.Bold))
        title_label.setStyleSheet("color: #1E293B; margin-bottom: 5px;")
        
        # 欢迎语
        welcome_label = QLabel("欢迎回来，请登录您的账户")
        welcome_label.setAlignment(Qt.AlignCenter)
        welcome_label.setFont(QFont("Segoe UI", 12))
        welcome_label.setStyleSheet("color: #64748B;")
        
        header_layout.addWidget(icon_label)
        header_layout.addWidget(title_label)
        header_layout.addWidget(welcome_label)
        header_layout.addSpacing(40)
        
        main_layout.addLayout(header_layout)
        
        # 表单区域
        form_layout = QVBoxLayout()
        form_layout.setSpacing(20)
        
        # 用户名输入
        self.username_input = ModernInput("请输入用户名或邮箱", "👤")
        
        # 密码输入
        self.password_input = ModernInput("请输入密码", None, True)
        
        # 记住我和忘记密码
        options_layout = QHBoxLayout()
        
        self.remember_me = QCheckBox("记住我")
        self.remember_me.setStyleSheet("""
            QCheckBox {
                color: #64748B;
                font-size: 13px;
            }
            QCheckBox::indicator {
                width: 16px;
                height: 16px;
            }
        """)
        
        forgot_btn = QPushButton("忘记密码？")
        forgot_btn.setCursor(Qt.PointingHandCursor)
        forgot_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                color: #4F46E5;
                font-size: 13px;
                text-decoration: underline;
            }
            QPushButton:hover {
                color: #4338CA;
            }
        """)
        forgot_btn.clicked.connect(self.on_forgot_password)
        
        options_layout.addWidget(self.remember_me)
        options_layout.addStretch()
        options_layout.addWidget(forgot_btn)
        
        form_layout.addWidget(self.username_input)
        form_layout.addWidget(self.password_input)
        form_layout.addLayout(options_layout)
        form_layout.addSpacing(30)
        
        main_layout.addLayout(form_layout)
        
        # 登录按钮
        self.login_button = GradientButton("登 录 系 统", "#4F46E5", "#7C3AED")
        self.login_button.clicked.connect(self.on_login_clicked)
        main_layout.addWidget(self.login_button)
        
        # 注册选项
        register_layout = QHBoxLayout()
        register_layout.setAlignment(Qt.AlignCenter)
        
        register_label = QLabel("还没有账户？")
        register_label.setStyleSheet("color: #64748B; font-size: 13px;")
        
        register_btn = QPushButton("立即注册")
        register_btn.setCursor(Qt.PointingHandCursor)
        register_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                color: #4F46E5;
                font-size: 13px;
                font-weight: 600;
                padding: 2px 8px;
            }
            QPushButton:hover {
                color: #4338CA;
                text-decoration: underline;
            }
        """)
        register_btn.clicked.connect(self.on_register_clicked)
        
        register_layout.addWidget(register_label)
        register_layout.addWidget(register_btn)
        
        main_layout.addSpacing(20)
        main_layout.addLayout(register_layout)
        
        # 底部信息
        footer_layout = QVBoxLayout()
        footer_layout.setAlignment(Qt.AlignCenter)
        footer_layout.setSpacing(8)
        
        version_label = QLabel("智慧课程管理系统 v2.0")
        version_label.setStyleSheet("color: #94A3B8; font-size: 12px;")
        
        copyright_label = QLabel("© 2024 智慧教育科技 版权所有")
        copyright_label.setStyleSheet("color: #CBD5E1; font-size: 11px;")
        
        footer_layout.addWidget(version_label)
        footer_layout.addWidget(copyright_label)
        
        main_layout.addStretch()
        main_layout.addLayout(footer_layout)
        
        # 设置窗口布局
        window_layout = QVBoxLayout(self)
        window_layout.setContentsMargins(0, 0, 0, 0)
        window_layout.addWidget(container)
        
        # 加载保存的登录信息
        self.load_saved_credentials()
    
    def load_saved_credentials(self):
        """加载保存的登录信息"""
        try:
            # 这里可以添加从配置文件或数据库加载保存的凭据
            pass
        except:
            pass
    
    def hash_password(self, password):
        """哈希密码（实际应用中应使用更安全的哈希算法）"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def on_login_clicked(self):
        """处理登录按钮点击事件"""
        username = self.username_input.text()
        password = self.password_input.text()
        
        # 验证输入
        if not username or not password:
            self.show_error_message("请输入用户名和密码！")
            self.shake_input(self.username_input if not username else self.password_input)
            return
        
        # 显示加载状态
        self.login_button.setText("正在验证...")
        self.login_button.setEnabled(False)
        
        self.validate_user(username, password)
        
        self.login_button.setText("登 录 系 统")
        self.login_button.setEnabled(True)
    
    def on_register_clicked(self):
        """处理注册按钮点击"""
        QMessageBox.information(self, "注册功能", "注册功能即将推出！")
    
    def on_forgot_password(self):
        """处理忘记密码"""
        QMessageBox.information(self, "重置密码", "密码重置功能即将推出！")
    
    def save_credentials(self, username, password):
        """保存登录凭证"""
        # 这里可以添加保存到配置文件或数据库的逻辑
        pass
        
    def save_user_session(self, user_data):
        """保存用户会话信息"""
        # 可以将用户信息保存到全局变量、配置文件或内存中
        # 供后续页面使用
        pass
    
    def show_error_message(self, message):
        """显示错误消息"""
        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Critical)
        msg.setWindowTitle("登录错误")
        msg.setText(message)
        msg.setStyleSheet("""
            QMessageBox {
                background: white;
                font-family: 'Segoe UI', 'Microsoft YaHei', sans-serif;
            }
            QLabel {
                color: #1E293B;
                font-size: 14px;
            }
        """)
        msg.exec()
    
    def shake_input(self, input_widget):
        """抖动输入框动画"""
        animation = QPropertyAnimation(input_widget, b"pos")
        animation.setDuration(200)
        animation.setLoopCount(2)
        animation.setKeyValueAt(0, input_widget.pos())
        animation.setKeyValueAt(0.25, input_widget.pos() + QSize(10, 0))
        animation.setKeyValueAt(0.75, input_widget.pos() + QSize(-10, 0))
        animation.setKeyValueAt(1, input_widget.pos())
        animation.setEasingCurve(QEasingCurve.InOutSine)
        animation.start()
    
    def mousePressEvent(self, event):
        """实现窗口拖动"""
        if event.button() == Qt.LeftButton:
            self.drag_pos = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()
    
    def mouseMoveEvent(self, event):
        """实现窗口拖动"""
        if event.buttons() == Qt.LeftButton and hasattr(self, 'drag_pos'):
            self.move(event.globalPos() - self.drag_pos)
            event.accept()