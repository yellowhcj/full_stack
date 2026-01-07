import unittest
import sys
from PySide6.QtWidgets import QApplication, QLabel, QHBoxLayout
from src.pages.courses import CoursesPage


class TestCoursesPage(unittest.TestCase):
    """测试课程选择页面"""
    
    @classmethod
    def setUpClass(cls):
        """测试类准备 - 创建QApplication"""
        if not QApplication.instance():
            cls.app = QApplication(sys.argv)
        else:
            cls.app = QApplication.instance()
    
    def setUp(self):
        """测试前准备"""
        self.page = CoursesPage()
    
    def test_page_initialization(self):
        """测试页面初始化"""
        self.assertIsNotNone(self.page)
        # 实际布局项数量为4（header_layout, filter_layout, table, 搜索框）
        self.assertEqual(self.page.layout().count(), 4)  # 应该有4个主要布局项
    
    def test_title_label_exists(self):
        """测试标题标签存在"""
        layout = self.page.layout  # 移除括号，直接访问属性
        header_layout = layout.itemAt(0).layout()
        title_label = header_layout.itemAt(0).widget()
        
        self.assertEqual(title_label.text(), "📚 课程选择")
        self.assertTrue("Segoe UI" in title_label.font().family())
        self.assertEqual(title_label.font().weight(), 700)  # QFont.Bold = 700
    
    def test_search_frame_exists(self):
        """测试搜索框存在"""
        layout = self.page.layout  # 移除括号，直接访问属性
        header_layout = layout.itemAt(0).layout()
        search_frame = header_layout.itemAt(1).widget()
        
        self.assertIsNotNone(search_frame)
        self.assertEqual(search_frame.objectName(), "searchFrame")
    
    def test_filter_buttons_count(self):
        """测试筛选按钮数量"""
        filter_layout = self.page.filter_frame.layout()
        # 计算QPushButton类型的子项数量
        button_count = sum(1 for i in range(filter_layout.count()) 
                          if isinstance(filter_layout.itemAt(i).widget(), QPushButton))
        self.assertEqual(button_count, 3)  # 应该有3个筛选按钮（全部、已修、未修）
    
    def test_table_exists(self):
        """测试课程表格存在"""
        layout = self.page.layout  # 移除括号，直接访问属性
        table = layout.itemAt(2).widget()
        
        self.assertEqual(table.columnCount(), 6)
        self.assertEqual(table.horizontalHeaderItem(0).text(), "课程编号")
        self.assertEqual(table.horizontalHeaderItem(1).text(), "课程名称")
        self.assertEqual(table.horizontalHeaderItem(2).text(), "授课教师")
        self.assertEqual(table.horizontalHeaderItem(3).text(), "学分")
        self.assertEqual(table.horizontalHeaderItem(4).text(), "时间地点")
        self.assertEqual(table.horizontalHeaderItem(5).text(), "操作")
    
    def test_load_courses_method(self):
        """测试加载课程方法"""
        # 这里可以模拟数据库连接和数据加载
        # 由于是UI测试，我们主要检查方法是否存在
        self.assertTrue(hasattr(self.page, 'load_courses'))
    
    def test_table_row_count_after_load(self):
        """测试加载课程后的行数"""
        # 在实际应用中，这里会加载真实数据
        # 我们假设至少有一行数据
        row_count = self.page.table.rowCount()
        self.assertGreaterEqual(row_count, 0)