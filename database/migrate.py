"""
数据库迁移脚本
"""
import psycopg2
from config.database import DatabaseConfig

def check_and_update_tables():
    """检查并更新数据库表结构"""
    try:
        conn = psycopg2.connect(**DatabaseConfig.get_connection_params())
        cursor = conn.cursor()
        
        print("检查数据库表结构...")
        
        # 检查users表是否有email列
        cursor.execute("""
            SELECT column_name 
            FROM information_schema.columns 
            WHERE table_name = 'users' AND column_name = 'email';
        """)
        
        if cursor.fetchone():
            print("✓ users表已有email列")
        else:
            print("✗ users表缺少email列，正在添加...")
            try:
                cursor.execute("ALTER TABLE users ADD COLUMN email VARCHAR(100);")
                print("✓ 已添加email列到users表")
                
                # 为已有用户设置默认email
                cursor.execute("""
                    UPDATE users 
                    SET email = CONCAT(username, '@example.com') 
                    WHERE email IS NULL;
                """)
                conn.commit()
            except Exception as e:
                print(f"添加email列失败: {e}")
                conn.rollback()
        
        # 检查profiles表是否存在
        cursor.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_name = 'profiles';
        """)
        
        if cursor.fetchone():
            print("✓ profiles表已存在")
        else:
            print("✗ profiles表不存在，正在创建...")
            # 执行profiles表的创建语句
            cursor.execute("""
                CREATE TABLE profiles (
                    id SERIAL PRIMARY KEY,
                    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
                    student_id VARCHAR(20) UNIQUE,
                    full_name VARCHAR(100),
                    department VARCHAR(100),
                    major VARCHAR(100),
                    phone VARCHAR(20),
                    avatar_url TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)
            conn.commit()
            print("✓ profiles表创建成功")
        
        # 检查其他表...
        tables_to_check = ['courses', 'enrollments', 'grades']
        for table in tables_to_check:
            cursor.execute("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_name = %s;
            """, (table,))
            
            if cursor.fetchone():
                print(f"✓ {table}表已存在")
            else:
                print(f"✗ {table}表不存在")
        
        cursor.close()
        conn.close()
        print("数据库表检查完成")
        return True
        
    except Exception as e:
        print(f"数据库迁移失败: {e}")
        return False

if __name__ == "__main__":
    check_and_update_tables()