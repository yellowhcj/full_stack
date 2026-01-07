import psycopg2
from config.database import DatabaseConfig

def test_connection():
    """测试数据库连接并执行示例查询"""
    try:
        # 建立数据库连接
        connection = psycopg2.connect(DatabaseConfig.get_connection_string())
        cursor = connection.cursor()
        
        # 测试基本连接
        cursor.execute("SELECT version();")
        db_version = cursor.fetchone()[0]
        print(f"数据库版本: {db_version}")
        
        # 测试课程表查询
        cursor.execute("SELECT id, name, instructor FROM courses LIMIT 5;")
        courses = cursor.fetchall()
        
        if courses:
            print("\n课程信息:")
            for course in courses:
                print(f"ID: {course[0]}, 名称: {course[1]}, 教师: {course[2]}")
        else:
            print("\n课程表为空或不存在")
            
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"数据库连接失败: {e}")

if __name__ == "__main__":
    test_connection()