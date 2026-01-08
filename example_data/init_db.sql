-- 创建课程表
CREATE TABLE IF NOT EXISTS courses (
    id SERIAL PRIMARY KEY,
    course_code VARCHAR(10) UNIQUE NOT NULL,
    name VARCHAR(100) NOT NULL,
    instructor VARCHAR(100) NOT NULL,
    course_type VARCHAR(20) NOT NULL,
    credits INT NOT NULL,
    schedule VARCHAR(50) NOT NULL,
    location VARCHAR(50) NOT NULL,
    max_students INT NOT NULL,
    current_students INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 插入示例数据
INSERT INTO courses (course_code, name, instructor, course_type, credits, schedule, location, max_students, current_students) VALUES
('CS108', '数据结构进阶', '严教授', '专业课', 4, '周一 1-2节 (08:00-09:40)', '教学楼A-301', 60, 0),
('CS109', '算法分析', '李教授', '专业课', 3, '周一 1-2节 (08:00-09:40)', '教学楼A-302', 50, 0),  -- 与数据结构和高等数学时间冲突
('CS110', '数据库系统', '王教授', '专业课', 4, '周三 3-4节 (10:00-11:40)', '实验楼C-201', 70, 0),  -- 与数据结构与算法时间冲突
('CS111', '网络编程', '谢教授', '专业课', 3, '周三 5-6节 (14:00-15:40)', '实验楼C-202', 65, 0),  -- 与计算机网络时间冲突
('CS112', '操作系统原理', '林教授', '专业课', 4, '周四 1-2节 (08:00-09:40)', '教学楼B-301', 75, 0),  -- 与操作系统时间冲突
('CS113', '分布式系统', '马教授', '选修课', 3, '周五 3-4节 (10:00-11:40)', '教学楼B-502', 85, 0);  -- 与数据库原理时间冲突

-- 添加已满课程
INSERT INTO courses (course_code, name, instructor, course_type, credits, schedule, location, max_students, current_students) VALUES
('CS114', '人工智能导论', '吴教授', '专业课', 5, '周二 5-6节 (14:00-15:40)', '教学楼B-401', 40, 40),  -- 已满
('CS115', '机器学习', '周教授', '专业课', 5, '周三 1-2节 (08:00-09:40)', '教学楼B-402', 50, 50);  -- 已满

-- 添加高学分课程
INSERT INTO courses (course_code, name, instructor, course_type, credits, schedule, location, max_students, current_students) VALUES
('CS116', '深度学习', '李教授', '专业课', 6, '周四 5-6节 (14:00-15:40)', '教学楼B-403', 30, 0),
('CS117', '自然语言处理', '王教授', '专业课', 5, '周五 1-2节 (08:00-09:40)', '教学楼B-404', 40, 0);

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