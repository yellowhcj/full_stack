import unittest
import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)

# 导入所有页面测试
from pages.test_dashboard import TestDashboardPage
from pages.test_courses import TestCoursesPage
from pages.test_timetable import TestTimetablePage
from pages.test_grades import TestGradesPage
from pages.test_classmates import TestClassmatesPage
from pages.test_settings import TestSettingsPage
from pages.test_help import TestHelpPage


def create_test_suite():
    """创建测试套件"""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # 添加所有页面测试，使用TestLoader代替已弃用的makeSuite
    suite.addTest(loader.loadTestsFromTestCase(TestDashboardPage))
    suite.addTest(loader.loadTestsFromTestCase(TestCoursesPage))
    suite.addTest(loader.loadTestsFromTestCase(TestTimetablePage))
    suite.addTest(loader.loadTestsFromTestCase(TestGradesPage))
    suite.addTest(loader.loadTestsFromTestCase(TestClassmatesPage))
    suite.addTest(loader.loadTestsFromTestCase(TestSettingsPage))
    suite.addTest(loader.loadTestsFromTestCase(TestHelpPage))
    
    return suite


def main():
    """主函数，运行所有测试"""
    # 创建测试套件
    test_suite = create_test_suite()
    
    # 创建测试运行器
    runner = unittest.TextTestRunner(verbosity=2)
    
    # 运行测试
    result = runner.run(test_suite)
    
    # 返回测试结果
    return 0 if result.wasSuccessful() else 1


if __name__ == '__main__':
    sys.exit(main())