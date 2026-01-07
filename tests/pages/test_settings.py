import unittest
import sys
from PySide6.QtWidgets import QApplication, QLabel, QHBoxLayout, QCheckBox
from src.pages.settings import SettingsPage


class TestSettingsPage(unittest.TestCase):
    """测试系统设置页面"""
    
    @classmethod
    def setUpClass(cls):
        """测试类准备 - 创建QApplication"""
        if not QApplication.instance():
            cls.app = QApplication(sys.argv)
        else:
            cls.app = QApplication.instance()
    
    def setUp(self):
        """测试前准备"""
        self.page = SettingsPage()
    
    def test_page_initialization(self):
        """测试页面初始化"""
        self.assertIsNotNone(self.page)
        # 实际布局项数量为5（header_layout, info_card, security_card, notification_card, 伸缩器）
        self.assertEqual(self.page.layout.count(), 5)  # 应该有5个主要布局项
    
    def test_title_label_exists(self):
        """测试标题标签存在"""
        layout = self.page.layout
        self.assertGreater(layout.count(), 0, "主布局为空")
        header_layout = layout.itemAt(0).layout()
        title_label = header_layout.itemAt(0).widget()
        
        self.assertEqual(title_label.text(), "⚙️ 系统设置")
        self.assertEqual(title_label.font().weight(), 700)  # QFont.Bold = 700
    
    def test_info_card_exists(self):
        """测试个人信息卡片存在"""
        layout = self.page.layout
        if layout.count() > 0:
            info_card = layout.itemAt(1).widget()
            self.assertIsNotNone(info_card, "个人信息卡片不存在")
        else:
            self.fail("主布局为空")
    
    def test_security_card_exists(self):
        """测试账户安全卡片存在"""
        layout = self.page.layout
        security_card = layout.itemAt(2).widget()
        
        self.assertEqual(security_card.objectName(), "账户安全")
        self.assertEqual(security_card.objectName(), "账户安全")  # 确保 objectName 正确
    
    def test_notification_card_exists(self):
        """测试通知设置卡片存在"""
        layout = self.page.layout
        notification_card = layout.itemAt(3).widget()
        
        self.assertEqual(notification_card.objectName(), "通知设置")
        self.assertEqual(notification_card.objectName(), "通知设置")  # 确保 objectName 正确
    
    def test_username_field_exists(self):
        """测试用户名字段存在"""
        layout = self.page.layout
        info_card = layout.itemAt(1).widget()
        info_layout = info_card.layout()
        username_layout = info_layout.itemAt(0).layout()
        username_label = username_layout.itemAt(0).widget()
        
        self.assertEqual(username_label.text(), "用户名：")
    
    def test_nickname_input_exists(self):
        """测试昵称输入框存在"""
        layout = self.page.layout
        info_card = layout.itemAt(1).widget()
        info_layout = info_card.layout()
        nickname_layout = info_layout.itemAt(1).layout()
        nickname_input = nickname_layout.itemAt(1).widget()
        
        self.assertEqual(nickname_input.text(), "张三同学")
    
    def test_save_button_exists(self):
        """测试保存按钮存在"""
        layout = self.page.layout
        save_layout = layout.itemAt(layout.count() - 1).layout()
        save_btn = save_layout.itemAt(1).widget()
        
        self.assertEqual(save_btn.text(), "保 存 更 改")
    
    def test_change_password_button_exists(self):
        """测试修改密码按钮存在"""
        layout = self.page.layout
        security_card = layout.itemAt(2).widget()
        security_layout = security_card.layout()
        password_layout = security_layout.itemAt(security_layout.count() - 2).layout()  # 获取倒数第二个布局项（修改密码按钮的布局）
        change_password_btn = password_layout.itemAt(1).widget()
        
        self.assertEqual(change_password_btn.text(), "修改")
    
    def test_grade_notify_checkbox_exists(self):
        """测试成绩通知复选框存在"""
        layout = self.page.layout
        notification_card = layout.itemAt(3).widget()
        notification_layout = notification_card.layout()
        grade_notify_layout = notification_layout.itemAt(notification_layout.count() - 2).layout()  # 获取倒数第二个布局项（成绩通知复选框的布局）
        grade_notify_checkbox = grade_notify_layout.itemAt(1).widget()
        
        self.assertIsInstance(grade_notify_checkbox, QCheckBox)
    
    def test_setup_ui_method(self):
        """测试setup_ui方法"""
        # 检查方法是否存在
        self.assertTrue(hasattr(self.page, 'setup_ui'))