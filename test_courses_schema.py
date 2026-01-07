import unittest
from config.database import create_connection


class TestCoursesTableSchema(unittest.TestCase):
    """测试courses表的结构"""
    
    def setUp(self):
        """测试前设置"""
        self.conn = create_connection()
        self.assertIsNotNone(self.conn, "数据库连接失败")
        self.cursor = self.conn.cursor()
    
    def tearDown(self):
        """测试后清理"""
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
    
    def test_table_exists(self):
        """测试courses表是否存在"""
        self.cursor.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public' 
            AND table_name = 'courses'
        """)
        self.assertIsNotNone(self.cursor.fetchone(), "courses表不存在")
    
    def test_column_names(self):
        """测试courses表的列名"""
        self.cursor.execute("""
            SELECT column_name 
            FROM information_schema.columns 
            WHERE table_schema = 'public' 
            AND table_name = 'courses'
            ORDER BY ordinal_position
        """)
        columns = [row[0] for row in self.cursor.fetchall()]
        print("\n[TEST] courses表的实际列名:", columns)
        
        # 验证必要列是否存在
        required_columns = ['id', 'name']
        for col in required_columns:
            self.assertIn(col, columns, f"列 '{{col}}' 不存在于courses表中")
        
        # 可选列检查（根据实际需求）
        optional_columns = ['code', 'credit', 'teacher_name', 'schedule', 'location', 'capacity', 'enrolled']
        found_columns = [col for col in optional_columns if col in columns]
        print(f"[TEST] 找到的可选列: {', '.join(found_columns) if found_columns else '无'}")
        
    def test_sample_data(self):
        """测试courses表中的示例数据"""
        try:
            self.cursor.execute("SELECT * FROM courses LIMIT 1")
            row = self.cursor.fetchone()
            if row:
                print("[TEST] 示例课程数据:", row)
                # 验证id和name不为空
                self.assertIsNotNone(row[0], "id字段为空")
                self.assertIsNotNone(row[1], "name字段为空")
            else:
                print("[TEST] courses表中没有数据")
        except Exception as e:
            self.fail(f"查询courses表失败: {str(e)}")


if __name__ == '__main__':
    unittest.main()