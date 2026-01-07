import psycopg2
from config.database import DatabaseConfig

def check_database_schema():
    """检查数据库模式和表结构"""
    try:
        # 建立数据库连接
        connection = psycopg2.connect(DatabaseConfig.get_connection_string())
        cursor = connection.cursor()
        
        # 查询当前数据库中的所有表
        cursor.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public' 
            ORDER BY table_name;
        """)
        tables = cursor.fetchall()
        
        print("数据库中的表：")
        for table in tables:
            print(f"- {table[0]}")
        
        # 如果有courses表，显示其结构
        if ('courses',) in tables:
            cursor.execute("""
                SELECT column_name, data_type 
                FROM information_schema.columns 
                WHERE table_name = 'courses' 
                ORDER BY ordinal_position;
            """)
            columns = cursor.fetchall()
            print("\ncourses表结构：")
            for column in columns:
                print(f"{column[0]}: {column[1]}")
        
        # 如果有users表，显示其结构
        if ('users',) in tables:
            cursor.execute("""
                SELECT column_name, data_type 
                FROM information_schema.columns 
                WHERE table_name = 'users' 
                ORDER BY ordinal_position;
            """)
            columns = cursor.fetchall()
            print("\nusers表结构：")
            for column in columns:
                print(f"{column[0]}: {column[1]}")
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"数据库检查失败: {e}")

if __name__ == "__main__":
    check_database_schema()