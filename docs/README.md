# 智慧课程管理系统

一个现代化的课程管理和选课系统，专为学校和培训机构设计。

## 项目概述

智慧课程管理系统是一个基于Python和PySide6的桌面应用程序，提供完整的课程管理功能。系统采用现代化UI设计，包含仪表盘、课程选择、课表管理、成绩查询等模块。

### 主要特性

- **现代化界面**：采用卡片式设计，支持渐变、阴影等视觉效果
- **多角色支持**：学生、教师、管理员不同权限管理
- **完整课程管理**：课程查询、选课、退课、评价
- **个人中心**：用户信息管理、密码修改
- **数据可视化**：学习进度、出勤率等统计图表
- **通知系统**：实时消息提醒

## 技术栈

- Python 3.8+
- PySide6 (Qt for Python)
- PostgreSQL 12+
- bcrypt 密码加密
- python-dotenv 环境变量管理

## 安装与运行

### 环境要求

- Python 3.8+
- PostgreSQL 12+
- 现代操作系统（Windows 10/11, macOS 10.15+, Ubuntu 18.04+）

### 安装步骤

1. 克隆或下载项目
   ```bash
   git clone https://github.com/yourusername/course-management.git
   cd course-management
   ```

2. 创建虚拟环境并安装依赖
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   # 或
   venv\Scripts\activate    # Windows

   pip install -r requirements.txt
   ```

3. 配置数据库
   复制环境变量示例文件：
   ```bash
   cp .env.example .env
   ```
   
   编辑 `.env` 文件，配置数据库连接信息：
   ```env
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=course_management
   DB_USER=postgres
   DB_PASSWORD=your_password
   ```

4. 创建数据库表
   在PostgreSQL中执行 `database/schema.sql` 文件：
   ```bash
   psql -U postgres -d course_management -f database/schema.sql
   ```

5. 运行程序
   ```bash
   python main.py
   ```

## 目录结构

```
选课系统/
│
├── main.py                    # 主程序入口
├── requirements.txt           # 依赖包
├── .env                       # 环境变量配置
│
├── config/
│   └── database.py           # 数据库配置
│
├── database/
│   └── schema.sql            # 数据库表结构
│
├── utils/
│   └── helpers.py            # 工具函数
│
├── src/
│   ├── login_window.py      # 登录窗口
│   ├── main_window.py         # 主窗口
│
├── assets/                   # 资源文件目录
│   ├── icons/               # 图标
│   ├── images/              # 图片
│   └── styles/              # 样式表
│
└── docs/                    # 文档
    └── README.md            # 项目说明
```

## 许可证

本项目采用 MIT 许可证。详情请参阅 [LICENSE](LICENSE) 文件。

## 技术支持

如有任何问题，请联系：support@smart-edu.com