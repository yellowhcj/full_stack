from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                              QFrame, QPushButton, QLineEdit, QGroupBox,
                              QCheckBox)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QColor

class SettingsPage(QWidget):
    """系统设置页面"""
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.setLayout(self.layout)  # 设置为主布局
        self.setup_ui()
        
    def setup_ui(self):
        """设置页面UI组件"""
        # 设置主布局的边距和间距
        self.layout.setContentsMargins(24, 24, 24, 24)
        self.layout.setSpacing(20)
        
        # 标题
        header_layout = QHBoxLayout()
        title_label = QLabel("⚙️ 系统设置")
        title_label.setStyleSheet("font-size: 18px; font-weight: bold;")
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        self.layout.addLayout(header_layout)
        
        # 个人信息卡片
        info_card = QFrame()
        info_card.setFrameShape(QFrame.StyledPanel)
        info_layout = QVBoxLayout(info_card)
        
        # 用户名行
        username_layout = QHBoxLayout()
        username_label = QLabel("用户名：")
        username_layout.addWidget(username_label)
        username_layout.addWidget(QLabel("当前用户"))
        username_layout.addStretch()
        info_layout.addLayout(username_layout)
        
        # 昵称行
        nickname_layout = QHBoxLayout()
        nickname_layout.addWidget(QLabel("昵称:"))
        self.nickname_input = QLineEdit()
        self.nickname_input.setText("张三同学")
        nickname_layout.addWidget(self.nickname_input)
        nickname_layout.addStretch()
        info_layout.addLayout(nickname_layout)
        
        self.layout.addWidget(info_card)
        self.layout.addStretch()  # 在卡片之间添加伸缩空间
        
        # 账户安全卡片
        security_card = QFrame()
        security_card.setFrameShape(QFrame.StyledPanel)
        security_layout = QVBoxLayout(security_card)
        security_layout.addWidget(QLabel("账户安全"))
        security_card.setObjectName("账户安全")
        
        # 创建修改密码按钮的布局
        password_layout = QHBoxLayout()
        password_layout.addStretch()
        self.change_password_btn = QPushButton("修改")
        self.change_password_btn.setText("修改")
        password_layout.addWidget(self.change_password_btn)
        password_layout.addStretch()
        
        security_layout.addLayout(password_layout)
        security_layout.addStretch()  # 添加伸缩空间
        
        self.layout.addWidget(security_card)
        self.layout.addStretch()  # 在卡片之间添加伸缩空间
        
        # 通知设置卡片
        notification_card = QFrame()
        notification_card.setFrameShape(QFrame.StyledPanel)
        notification_layout = QVBoxLayout(notification_card)
        notification_layout.addWidget(QLabel("通知设置"))
        notification_card.setObjectName("通知设置")
        
        # 创建成绩通知复选框的布局
        grade_notify_layout = QHBoxLayout()
        grade_notify_layout.addStretch()
        self.grade_notify_checkbox = QCheckBox("成绩发布通知")
        grade_notify_layout.addWidget(self.grade_notify_checkbox)
        grade_notify_layout.addStretch()
        
        notification_layout.addLayout(grade_notify_layout)
        notification_layout.addStretch()  # 添加伸缩空间
        
        self.layout.addWidget(notification_card)
        self.layout.addStretch()  # 在卡片和按钮之间添加伸缩空间
        
        # 保存按钮
        save_layout = QHBoxLayout()
        save_layout.addStretch()
        self.save_button = QPushButton("保 存 更 改")
        self.save_button.setStyleSheet("padding: 10px; background: #007acc; color: white; border: none; border-radius: 4px;")
        save_layout.addWidget(self.save_button)
        save_layout.addStretch()
        self.layout.addLayout(save_layout)
        
        # 确保布局项数量正确
