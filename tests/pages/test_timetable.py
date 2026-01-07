import unittest
import sys
from PySide6.QtWidgets import QApplication, QLabel, QHBoxLayout
from src.pages.timetable import TimetablePage


class TestTimetablePage(unittest.TestCase):
    """测试我的课表页面"""
    
    @classmethod
    def setUpClass(cls):
        """测试类准备 - 创建QApplication"""
        if not QApplication.instance():
            cls.app = QApplication(sys.argv)
        else:
            cls.app = QApplication.instance()
    
    def setUp(self):
        """测试前准备"""
        self.page = TimetablePage()
    
    def test_page_initialization(self):
        """测试页面初始化"""
        self.assertIsNotNone(self.page)
        # 实际布局项数量为3（header_layout, table, 伸缩器）
        self.assertEqual(self.page.layout().count(), 3)  # 应该有3个主要布局项
    
    def test_title_label_exists(self):
        """测试标题标签存在"""
        layout = self.page.layout
        header_layout = layout.itemAt(0).layout()
        title_label = header_layout.itemAt(0).widget()
        
        self.assertEqual(title_label.text(), "📖 我的课表")
        self.assertTrue("Segoe UI" in title_label.font().family())
        self.assertEqual(title_label.font().weight(), 700)  # QFont.Bold = 700
    
    def test_date_frame_exists(self):
        """测试日期选择框存在"""
        layout = self.page.layout
        header_layout = layout.itemAt(0).layout()
        date_frame = header_layout.itemAt(1).widget()
        
        self.assertIsNotNone(date_frame)
        self.assertEqual(date_frame.objectName(), "dateFrame")
    
    def test_week_label_exists(self):
        """测试周标签存在"""
        layout = self.page.layout
        header_layout = layout.itemAt(0).layout()
        date_frame = header_layout.itemAt(1).widget()
        date_layout = date_frame.layout()
        week_label = date_layout.itemAt(1).widget()
        
        self.assertIn("年", week_label.text())
        self.assertIn("月", week_label.text())
        self.assertIn("日", week_label.text())
    
    def test_prev_button_exists(self):
        """测试上一周按钮存在"""
        layout = self.page.layout
        header_layout = layout.itemAt(0).layout()
        date_frame = header_layout.itemAt(1).widget()
        date_layout = date_frame.layout()
        prev_btn = date_layout.itemAt(0).widget()
        
        self.assertEqual(prev_btn.text(), "← 上周")
    
    def test_next_button_exists(self):
        """测试下一周按钮存在"""
        layout = self.page.layout
        header_layout = layout.itemAt(0).layout()
        date_frame = header_layout.itemAt(1).widget()
        date_layout = date_frame.layout()
        next_btn = date_layout.itemAt(2).widget()
        
        self.assertEqual(next_btn.text(), "下周 →")
    
    def test_table_exists(self):
        """测试课表表格存在"""
        layout = self.page.layout
        table = layout.itemAt(1).widget()
        
        self.assertEqual(table.columnCount(), 6)
        self.assertEqual(table.horizontalHeaderItem(0).text(), "")
        self.assertEqual(table.horizontalHeaderItem(1).text(), "周一")
        self.assertEqual(table.horizontalHeaderItem(2).text(), "周二")
        self.assertEqual(table.horizontalHeaderItem(3).text(), "周三")
        self.assertEqual(table.horizontalHeaderItem(4).text(), "周四")
        self.assertEqual(table.horizontalHeaderItem(5).text(), "周五")
    
    def test_setup_timetable_example_method(self):
        """测试设置示例课表方法"""
        # 这里可以检查方法是否存在
        self.assertTrue(hasattr(self.page, 'setup_timetable_example'))
    
    def test_table_row_count_after_setup(self):
        """测试设置课表后的行数"""
        row_count = self.page.table.rowCount()
        self.assertGreaterEqual(row_count, 0)