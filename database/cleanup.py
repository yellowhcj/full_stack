import sys
import os

# 将项目根目录添加到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

"""
清理数据库脚本
"""
import psycopg2
from config.database import DatabaseConfig

def drop_all_tables():
    """删除所有表（谨慎使用！）"""
    confirmation = input("此操作将删除所有表和数据！请输入 'yes' 确认：")
    if confirmation.lower() != 'yes':
        print("操作取消")
        return False
    
    try:
        conn = psycopg2.connect(**DatabaseConfig.get_connection_params())
        cursor = conn.cursor()
        
        # 获取所有表名
        cursor.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public'
            ORDER BY table_name;
        """)
        
        tables = cursor.fetchall()
        
        if not tables:
            print("数据库中没有表")
            return True
        
        print("将删除以下表:")
        for table in tables:
            print(f"  - {table[0]}")
        
        # 禁用外键约束
        cursor.execute("SET session_replication_role = 'replica';")
        
        # 删除所有表
        for table in tables:
            try:
                cursor.execute(f'DROP TABLE IF EXISTS "{table[0]}" CASCADE;')
                print(f"已删除表: {table[0]}")
            except Exception as e:
                print(f"删除表 {table[0]} 失败: {e}")
        
        # 启用外键约束
        cursor.execute("SET session_replication_role = 'origin';")
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print("所有表已删除")
        return True
        
    except Exception as e:
        print(f"清理数据库失败: {e}")
        return False

if __name__ == "__main__":
    drop_all_tables()