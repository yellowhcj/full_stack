"""
数据库表初始化脚本
"""
import psycopg2
from config.database import DatabaseConfig
import os

def init_database_tables():
    """初始化所有数据库表"""
    try:
        # 读取schema.sql文件
        schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
        with open(schema_path, 'r', encoding='utf-8') as f:
            sql_commands = f.read()
        
        # 连接数据库
        conn = psycopg2.connect(**DatabaseConfig.get_connection_params())
        conn.autocommit = False  # 确保使用事务
        cursor = conn.cursor()
        
        print("正在初始化数据库表...")
        
        # 分割SQL命令（按分号和换行）
        commands = []
        current_command = ""
        
        for line in sql_commands.split('\n'):
            stripped = line.strip()
            if stripped.startswith('--'):  # 跳过注释
                continue
            if stripped:  # 非空行
                current_command += line + ' '
                if ';' in stripped:  # 命令结束
                    commands.append(current_command.strip())
                    current_command = ""
        
        # 如果还有未结束的命令
        if current_command.strip():
            commands.append(current_command.strip())
        
        # 执行所有SQL命令，跳过已存在的错误
        success_count = 0
        error_count = 0
        
        for command in commands:
            if command:
                try:
                    cursor.execute(command)
                    success_count += 1
                except Exception as e:
                    # 如果错误是"关系已存在"或类似，继续执行
                    if "already exists" in str(e).lower() or "relation" in str(e).lower() and "exists" in str(e).lower():
                        print(f"表已存在，跳过创建: {command[:50]}...")
                        success_count += 1
                    else:
                        print(f"执行SQL失败: {command[:50]}...")
                        print(f"错误: {e}")
                        error_count += 1
        
        conn.commit()
        print(f"数据库表初始化完成！成功: {success_count}, 失败: {error_count}")
        
        # 验证表是否创建成功
        cursor.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public'
            ORDER BY table_name;
        """)
        
        tables = cursor.fetchall()
        print(f"数据库中的表: {[table[0] for table in tables]}")
        
        cursor.close()
        conn.close()
        
        return error_count == 0  # 如果没有错误，返回True
        
    except Exception as e:
        print(f"数据库初始化失败: {e}")
        import traceback
        traceback.print_exc()
        return False

def create_missing_tables():
    """只创建缺失的表"""
    try:
        conn = psycopg2.connect(**DatabaseConfig.get_connection_params())
        cursor = conn.cursor()
        
        # 检查grades表是否存在
        cursor.execute("""
            SELECT EXISTS (
                SELECT 1 FROM information_schema.tables 
                WHERE table_schema = 'public' AND table_name = 'grades'
            );
        """)
        
        grades_exists = cursor.fetchone()[0]
        
        if not grades_exists:
            print("创建缺失的grades表...")
            cursor.execute("""
                CREATE TABLE grades (
                    id SERIAL PRIMARY KEY,
                    enrollment_id INTEGER REFERENCES enrollments(id) ON DELETE CASCADE,
                    regular_grade DECIMAL(4, 1),
                    final_grade DECIMAL(4, 1),
                    total_grade DECIMAL(4, 1),
                    grade_point DECIMAL(3, 2),
                    status VARCHAR(20) DEFAULT 'pending',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)
            conn.commit()
            print("grades表创建成功")
        else:
            print("grades表已存在")
        
        cursor.close()
        conn.close()
        return True
        
    except Exception as e:
        print(f"创建表失败: {e}")
        return False