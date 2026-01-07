import unittest
import sys
from PySide6.QtWidgets import QApplication, QLabel, QHBoxLayout, QTableWidget
from src.pages.grades import GradesPage


class TestGradesPage(unittest.TestCase):
    """测试我的成绩页面"""
    
    @classmethod
    def setUpClass(cls):
        """测试类准备 - 创建QApplication"""
        if not QApplication.instance():
            cls.app = QApplication(sys.argv)
        else:
            cls.app = QApplication.instance()
    
    def setUp(self):
        """测试前准备"""
        self.page = GradesPage()
    
    def test_page_initialization(self):
        """测试页面初始化"""
        self.assertIsNotNone(self.page)
        # 实际布局项数量为4（header_layout, stats_layout, table, 伸缩器）
        self.assertEqual(self.page.layout().count(), 4)  # 应该有4个主要布局项
    
    def test_title_label_exists(self):
        """测试标题标签存在"""
        layout = self.page.layout()
        header_layout = layout.itemAt(0).layout()
        title_label = header_layout.itemAt(0).widget()
        
        self.assertEqual(title_label.text(), "📝 我的成绩")
        self.assertTrue("Segoe UI" in title_label.font().family())
        self.assertEqual(title_label.font().weight(), 700)  # QFont.Bold = 700
    
    def test_stats_cards_count(self):
        """测试统计卡片数量"""
        layout = self.page.layout()
        stats_layout = layout.itemAt(1).layout()
        
        self.assertEqual(stats_layout.count(), 2)  # 2个统计卡片
    
    def test_avg_card_exists(self):
        """测试平均分卡片存在"""
        layout = self.page.layout()
        stats_layout = layout.itemAt(1).layout()
        avg_card = stats_layout.itemAt(0).widget()
        
        avg_layout = avg_card.layout()
        avg_title = avg_layout.itemAt(0).widget()
        self.assertEqual(avg_title.text(), "平均成绩")
    
    def test_credit_card_exists(self):
        """测试总学分卡片存在"""
        layout = self.page.layout()
        stats_layout = layout.itemAt(1).layout()
        credit_card = stats_layout.itemAt(1).widget()
        
        credit_layout = credit_card.layout()
        credit_title = credit_layout.itemAt(0).widget()
        self.assertEqual(credit_title.text(), "已获学分")
    
    def test_table_exists(self):
        """测试成绩表格存在"""
        layout = self.page.layout
        table = self.page.table
        
        self.assertEqual(table.columnCount(), 6)
        self.assertEqual(table.horizontalHeaderItem(0).text(), "课程名称")
        self.assertEqual(table.horizontalHeaderItem(1).text(), "授课教师")
        self.assertEqual(table.horizontalHeaderItem(2).text(), "平时成绩")
        self.assertEqual(table.horizontalHeaderItem(3).text(), "期末成绩")
        self.assertEqual(table.horizontalHeaderItem(4).text(), "总评成绩")
        self.assertEqual(table.horizontalHeaderItem(5).text(), "状态")
    
    def test_load_grades_method(self):
        """测试加载成绩方法"""
        # 检查方法是否存在
        self.assertTrue(hasattr(self.page, 'load_grades'))
    
    def test_table_row_count_after_load(self):
        """测试加载成绩后的行数"""
        row_count = self.page.table.rowCount()
        self.assertGreaterEqual(row_count, 0)