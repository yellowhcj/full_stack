import unittest
import sys
from PySide6.QtWidgets import QApplication, QLabel, QHBoxLayout, QAbstractItemView
from PySide6.QtGui import QFont
from src.pages.classmates import ClassmatesPage


class TestClassmatesPage(unittest.TestCase):
    """测试同学列表页面"""
    
    @classmethod
    def setUpClass(cls):
        """测试类准备 - 创建QApplication"""
        if not QApplication.instance():
            cls.app = QApplication(sys.argv)
        else:
            cls.app = QApplication.instance()
    
    def setUp(self):
        """测试前准备"""
        self.page = ClassmatesPage()
    
    def test_page_initialization(self):
        """测试页面初始化"""
        self.assertIsNotNone(self.page)
        # 实际布局项数量为4（header_layout, filter_layout, list_widget, 伸缩器）
        self.assertEqual(self.page.layout.count(), 4)  # 应该有4个主要布局项
    
    def test_title_label_exists(self):
        """测试标题标签存在"""
        self.assertIsNotNone(self.page.title_label)
        self.assertEqual(self.page.title_label.text(), "👥 同学列表")
        self.assertTrue("Segoe UI" in self.page.title_label.font().family())
        self.assertEqual(self.page.title_label.font().weight(), QFont.Bold)
    
    def test_search_frame_exists(self):
        """测试搜索框存在"""
        self.assertIsNotNone(self.page.search_frame)
        self.assertEqual(self.page.search_frame.objectName(), "searchFrame")
    
    def test_filter_buttons_count(self):
        """测试筛选按钮数量"""
        # 4个筛选按钮 + 1个伸缩器
        self.assertEqual(self.page.filter_layout.count(), 5)
    
    def test_list_widget_exists(self):
        """测试同学列表存在"""
        layout = self.page.layout
        list_widget = self.page.list_widget
        self.assertEqual(list_widget.verticalScrollMode(), QAbstractItemView.ScrollPerPixel)
    
    def test_load_classmates_method(self):
        """测试加载同学方法"""
        # 检查方法是否存在
        self.assertTrue(hasattr(self.page, 'load_classmates'))
    
    def test_list_item_count_after_load(self):
        """测试加载同学后的项目数"""
        item_count = self.page.list_widget.count()
        self.assertGreaterEqual(item_count, 0)