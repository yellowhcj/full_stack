import psycopg2
from config.database import DatabaseConfig
import os


def init_database():
    """初始化数据库，创建所有必要表"""
    try:
        # 连接数据库
        conn = psycopg2.connect(**DatabaseConfig.get_connection_string())
        cursor = conn.cursor()
        
        # 检查profiles表是否存在
        cursor.execute("SELECT EXISTS (SELECT 1 FROM information_schema.tables WHERE table_name = 'profiles')")
        table_exists = cursor.fetchone()[0]
        
        if table_exists:
            print("数据库已初始化，courses表存在")
            return
        
        print("正在初始化数据库...")
        
        # 读取schema.sql
        schema_path = os.path.join(os.path.dirname(__file__), 'database', 'schema.sql')
        with open(schema_path, 'r', encoding='utf-8') as f:
            sql = f.read()
        
        # 执行SQL
        cursor.execute(sql)
        conn.commit()
        print("数据库初始化成功！")
        
        # 验证课程表数据
        cursor.execute("SELECT COUNT(*) FROM courses;")
        count = cursor.fetchone()[0]
        print(f"课程表中现有 {count} 条记录")
        
        # 验证用户表数据
        cursor.execute("SELECT COUNT(*) FROM users;")
        user_count = cursor.fetchone()[0]
        print(f"用户表中现有 {user_count} 条记录")
        
    except Exception as e:
        print(f"初始化数据库时出错: {str(e)}")
        if 'conn' in locals():
            conn.rollback()
    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'conn' in locals():
            conn.close()

def check_database():
    """检查数据库是否已正确初始化"""
    try:
        conn = psycopg2.connect(**DatabaseConfig.get_connection_string())
        cursor = conn.cursor()
        
        # 检查关键表是否存在
        tables = ['users', 'profiles', 'courses', 'enrollments']
        missing_tables = []
        
        for table in tables:
            cursor.execute(f"SELECT EXISTS (SELECT 1 FROM information_schema.tables WHERE table_name = %s)", (table,))
            if not cursor.fetchone()[0]:
                missing_tables.append(table)
        
        cursor.close()
        conn.close()
        
        return len(missing_tables) == 0, missing_tables
    except Exception as e:
        print(f"检查数据库时出错: {str(e)}")
        return False, []

if __name__ == "__main__":
    # 先检查数据库状态
    is_initialized, missing_tables = check_database()
    
    if not is_initialized:
        print(f"检测到缺少表: {', '.join(missing_tables)}")
        print("开始初始化数据库...")
        init_database()
    else:
        print("数据库已正确初始化")