import os
from dotenv import load_dotenv
import psycopg2

load_dotenv()

class DatabaseConfig:
    """数据库配置类"""
    
    @staticmethod
    def get_connection_string():
        """获取数据库连接字符串"""
        return f"host={os.getenv('DB_HOST', '192.168.88.131')} " \
               f"port={os.getenv('DB_PORT', '7654')} " \
               f"dbname={os.getenv('DB_NAME', 'hcj')} " \
               f"user={os.getenv('DB_USER', 'hcj')} " \
               f"password={os.getenv('DB_PASSWORD', 'Hcj@20051014')}"
    
    @staticmethod
    def get_config():
        """获取数据库配置"""
        return {
            'host': os.getenv('DB_HOST', '192.168.88.131'),
            'port': int(os.getenv('DB_PORT', 7654)),
            'database': os.getenv('DB_NAME', 'hcj'),
            'user': os.getenv('DB_USER', 'hcj'),
            'password': os.getenv('DB_PASSWORD', 'Hcj@20051014')
        }

def create_connection():
    """创建数据库连接"""
    try:
        config = DatabaseConfig.get_config()
        print(f"[DEBUG] 尝试连接到数据库: {config['host']}:{config['port']}/{config['database']}")
        connection = psycopg2.connect(
            host=config['host'],
            port=config['port'],
            database=config['database'],
            user=config['user'],
            password=config['password'],
            sslmode='disable',  # 添加SSL模式配置
            connect_timeout=10  # 添加10秒连接超时
        )
        print("[DEBUG] 数据库连接成功")
        return connection
    except Exception as e:
        print(f"[ERROR] 连接数据库失败: {e}")
        import traceback
        traceback.print_exc()
        return None