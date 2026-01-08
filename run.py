#!/usr/bin/env python3
"""
学生选课系统启动脚本
"""
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 检查数据库连接
from config.database import create_connection
from database.migrate import check_and_update_tables
from database.init_tables import init_database_tables, create_missing_tables

def check_database():
    """检查数据库连接和表结构"""
    print("正在检查数据库连接...")
    connection = create_connection()
    if connection:
        print("✓ 数据库连接成功")
        connection.close()
        return True
    else:
        print("✗ 数据库连接失败")
        return False

def main():
    """主启动函数"""
    print("=" * 50)
    print("学生选课系统 v2.0")
    print("=" * 50)
    
    # 检查数据库
    if not check_database():
        print("\n请确保数据库服务已启动，并检查配置文件中数据库连接设置。")
        input("按Enter键退出...")
        return
    
    # 检查并更新数据库表结构
    print("\n正在检查数据库表结构...")
    if check_and_update_tables():
        print("✓ 数据库表结构检查完成")
    else:
        print("✗ 数据库表结构检查失败")
    
    # 创建缺失的表
    print("\n正在创建缺失的表...")
    if create_missing_tables():
        print("✓ 缺失表创建完成")
    else:
        print("✗ 缺失表创建失败")
    
    # 初始化数据库表（只插入数据，跳过已有表的创建）
    print("\n正在初始化数据库表...")
    if init_database_tables():
        print("✓ 数据库表初始化完成")
    else:
        print("✗ 数据库表初始化失败")
    
    # 启动应用程序
    print("\n正在启动应用程序...")
    try:
        # 使用正确的导入路径
        import src.main
        src.main.main()
    except Exception as e:
        print(f"启动应用程序失败: {e}")
        import traceback
        traceback.print_exc()
        print("\n请确保所有依赖已正确安装。")
        print("安装依赖: pip install psycopg2-binary python-dotenv PySide6")
        input("按Enter键退出...")

if __name__ == "__main__":
    main()