import unittest
import sys
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                              QFrame, QPushButton, QLineEdit, QApplication)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QSizePolicy  # 添加缺失的导入
from src.pages.help import HelpPage


class TestHelpPage(unittest.TestCase):
    """测试帮助中心页面"""
    
    @classmethod
    def setUpClass(cls):
        """测试类准备 - 创建QApplication"""
        if not QApplication.instance():
            cls.app = QApplication(sys.argv)
        else:
            cls.app = QApplication.instance()
    
    def setUp(self):
        """测试前准备"""
        self.page = HelpPage()
    
    def test_page_initialization(self):
        """测试页面初始化"""
        self.assertIsNotNone(self.page)
        # 实际布局项数量为3（header_layout, content_layout, 伸缩器）
        self.assertEqual(self.page.layout.count(), 3)  # 应该有3个主要布局项
    
    def test_title_label_exists(self):
        """测试标题标签存在"""
        self.assertIsNotNone(self.page.title_label)
        self.assertEqual(self.page.title_label.text(), "ℹ️ 帮助中心")
        self.assertTrue("Segoe UI" in self.page.title_label.font().family())
        self.assertEqual(self.page.title_label.font().weight(), QFont.Bold)

    def test_search_frame_exists(self):
        """测试搜索框存在"""
        self.assertIsNotNone(self.page.search_frame)
        self.assertEqual(self.page.search_frame.objectName(), "searchFrame")

    def test_nav_frame_exists(self):
        """测试导航框架存在"""
        self.assertIsNotNone(self.page.nav_frame)
        self.assertEqual(self.page.nav_frame.sizePolicy().horizontalPolicy(), QSizePolicy.Policy.Preferred)
        self.assertEqual(self.page.nav_frame.width(), 200)

    def test_content_frame_exists(self):
        """测试内容框架存在"""
        self.assertIsNotNone(self.page.content_frame)

    def test_categories_count(self):
        """测试分类按钮数量"""
        nav_layout = self.page.nav_frame.layout()
        # 4个分类按钮
        self.assertEqual(nav_layout.count(), 4)

    def test_guide_title_exists(self):
        """测试新手指南标题存在"""
        content_layout = self.page.content_frame.layout()
        guide_title = content_layout.itemAt(0).widget()
        self.assertEqual(guide_title.text(), "新手指南")
    
    def test_setup_ui_method(self):
        """测试setup_ui方法"""
        # 检查方法是否存在
        self.assertTrue(hasattr(self.page, 'setup_ui'))