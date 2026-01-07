import unittest
import sys
from PySide6.QtWidgets import QApplication, QLabel, QVBoxLayout
from src.pages.dashboard import DashboardPage


class TestDashboardPage(unittest.TestCase):
    """测试仪表盘页面"""
    
    @classmethod
    def setUpClass(cls):
        """测试类准备 - 创建QApplication"""
        if not QApplication.instance():
            cls.app = QApplication(sys.argv)
        else:
            cls.app = QApplication.instance()
    
    def setUp(self):
        """测试前准备"""
        self.page = DashboardPage()
    
    def test_page_initialization(self):
        """测试页面初始化"""
        self.assertIsNotNone(self.page)
        # 实际布局项数量为4（header_layout, stats_layout, middle_layout, quick_actions）
        self.assertEqual(self.page.layout().count(), 4)  # 应该有4个主要布局项
    
    def test_welcome_label_exists(self):
        """测试欢迎标签存在"""
        layout = self.page.layout()
        header_layout = layout.itemAt(0).layout()
        welcome_label = header_layout.itemAt(0).widget()
        
        self.assertEqual(welcome_label.text(), "欢迎回来，张三同学！")
        self.assertTrue("Segoe UI" in welcome_label.font().family())
        self.assertEqual(welcome_label.font().weight(), 700)  # QFont.Bold = 700
    
    def test_date_label_exists(self):
        """测试日期标签存在"""
        layout = self.page.layout()
        header_layout = layout.itemAt(0).layout()
        date_label = header_layout.itemAt(1).widget()
        
        self.assertIn("年", date_label.text())
        self.assertIn("月", date_label.text())
        self.assertIn("日", date_label.text())
    
    def test_stats_cards_count(self):
        """测试统计卡片数量"""
        layout = self.page.layout()
        stats_layout = layout.itemAt(1).layout()
        
        self.assertEqual(stats_layout.count(), 4)  # 4个统计卡片
    
    def test_quick_actions_exists(self):
        """测试快速操作区域存在"""
        layout = self.page.layout()
        quick_actions = layout.itemAt(3).widget()
        
        self.assertEqual(quick_actions.title(), "⚡ 快速操作")
    
    def test_today_courses_exists(self):
        """测试今日课程区域存在"""
        layout = self.page.layout()
        middle_layout = layout.itemAt(2).layout()
        today_courses = middle_layout.itemAt(0).widget()
        
        self.assertEqual(today_courses.title(), "📅 今日课程")
    
    def test_notifications_exists(self):
        """测试通知区域存在"""
        layout = self.page.layout()
        middle_layout = layout.itemAt(2).layout()
        notifications = middle_layout.itemAt(1).widget()
        
        self.assertEqual(notifications.title(), "📢 系统通知")