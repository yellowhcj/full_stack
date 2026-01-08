"""
数据库管理模块
"""
import psycopg2
from config.database import DatabaseConfig

class DatabaseManager:
    """数据库管理器"""
    
    @staticmethod
    def create_connection():
        """创建数据库连接"""
        try:
            params = DatabaseConfig.get_connection_params()
            connection = psycopg2.connect(**params)
            return connection
        except Exception as e:
            print(f"创建数据库连接失败: {e}")
            return None
    
    @staticmethod
    def execute_query(query, params=None, fetch=False):
        """执行SQL查询"""
        connection = None
        cursor = None
        try:
            connection = DatabaseManager.create_connection()
            if not connection:
                return None
            
            cursor = connection.cursor()
            cursor.execute(query, params or ())
            
            if fetch:
                result = cursor.fetchall()
            else:
                connection.commit()
                result = None
            
            return result
            
        except Exception as e:
            print(f"执行查询失败: {e}")
            if connection:
                connection.rollback()
            return None
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()
    
    @staticmethod
    def check_table_exists(table_name):
        """检查表是否存在"""
        query = """
            SELECT EXISTS (
                SELECT 1 
                FROM information_schema.tables 
                WHERE table_name = %s
            );
        """
        result = DatabaseManager.execute_query(query, (table_name,), fetch=True)
        return result[0][0] if result else False
    
    @staticmethod
    def get_table_columns(table_name):
        """获取表的列信息"""
        query = """
            SELECT column_name, data_type 
            FROM information_schema.columns 
            WHERE table_name = %s 
            ORDER BY ordinal_position;
        """
        return DatabaseManager.execute_query(query, (table_name,), fetch=True)