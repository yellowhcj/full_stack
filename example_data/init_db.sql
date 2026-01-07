-- 创建课程表
CREATE TABLE IF NOT EXISTS courses (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    instructor VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 插入示例数据
INSERT INTO courses (name, instructor) VALUES
('数据库系统', '张教授'),
('算法设计与分析', '李教授'),
('操作系统原理', '王教授'),
('计算机网络', '赵教授'),
('软件工程', '陈教授');

-- 创建用户表（可选，用于未来扩展）
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) DEFAULT 'student',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 为演示目的创建默认用户
-- 注意：在实际应用中，密码应该经过哈希处理
INSERT INTO users (username, password_hash, role) 
VALUES ('admin', 'admin123', 'admin') 
ON CONFLICT (username) DO NOTHING;