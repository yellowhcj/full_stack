DROP TABLE IF EXISTS grades CASCADE;
DROP TABLE IF EXISTS enrollments CASCADE;
DROP TABLE IF EXISTS courses CASCADE;
DROP TABLE IF EXISTS profiles CASCADE;
DROP TABLE IF EXISTS users CASCADE;

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    email VARCHAR(100) UNIQUE,
    role VARCHAR(20) DEFAULT 'student',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE profiles (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    student_id VARCHAR(20) UNIQUE,
    full_name VARCHAR(100),
    department VARCHAR(100),
    major VARCHAR(100),
    avatar_url TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE courses (
    id SERIAL PRIMARY KEY,
    course_code VARCHAR(20) UNIQUE NOT NULL,
    name VARCHAR(100) NOT NULL,
    instructor VARCHAR(100) NOT NULL,
    course_type VARCHAR(20) DEFAULT '专业课',
    credits INTEGER DEFAULT 2,
    max_students INTEGER DEFAULT 50,
    current_students INTEGER DEFAULT 0,
    semester VARCHAR(20) DEFAULT '2024春季',
    schedule TEXT,
    location VARCHAR(100),
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE enrollments (
    id SERIAL PRIMARY KEY,
    student_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    course_id INTEGER REFERENCES courses(id) ON DELETE CASCADE,
    semester VARCHAR(20),
    status VARCHAR(20) DEFAULT 'enrolled',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(student_id, course_id, semester)
);

CREATE TABLE grades (
    id SERIAL PRIMARY KEY,
    enrollment_id INTEGER REFERENCES enrollments(id) ON DELETE CASCADE,
    regular_grade DECIMAL(4, 1),
    final_grade DECIMAL(4, 1),
    total_grade DECIMAL(4, 1),
    grade_point DECIMAL(3, 2),
    status VARCHAR(20) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO users (username, password_hash, role) VALUES 
('admin', 'admin123', 'admin'),
('student', '123456', 'student');

INSERT INTO profiles (user_id, student_id, full_name, department, major) 
VALUES ((SELECT id FROM users WHERE username='student'), '2024001', '演示同学', '计算机学院', '软件工程');

INSERT INTO courses (course_code, name, instructor, course_type, credits, schedule, location, max_students, current_students) VALUES
('CS101', '高等数学(上)', '张伟', '专业课', 5, '周一 1-2节 (08:00-09:40)', '教学楼A-301', 100, 45),
('PE001', '篮球基础', '刘翔', '体育课', 2, '周一 3-4节 (10:00-11:40)', '体育馆主馆', 30, 28),
('GE101', '西方哲学史', '苏格拉底', '选修课', 2, '周一 7-8节 (14:00-15:40)', '文科楼B-102', 120, 110),
-- 新增周一晚间课程 9-10节
('CS117', 'Java程序设计', 'James Gosling', '专业课', 3, '周一 9-10节 (19:00-20:40)', '实验楼C-301', 70, 65),
-- 新增周一晚间课程 11-12节
('GE107', '摄影技巧', '陈凯歌', '选修课', 2, '周一 11-12节 (21:00-22:40)', '多媒体教室2', 80, 45);

INSERT INTO courses (course_code, name, instructor, course_type, credits, schedule, location, max_students, current_students) VALUES
('CS102', 'Python程序设计', 'Guido', '专业课', 3, '周二 1-2节 (08:00-09:40)', '实验楼C-205', 60, 58),
('CS103', '大学英语III', 'Smith', '专业课', 3, '周二 1-2节 (08:00-09:40)', '外语楼D-401', 45, 12),
('GE102', '影视鉴赏', '张艺谋', '选修课', 2, '周二 9-10节 (19:00-20:40)', '多媒体厅', 200, 150),
-- 新增周二晚间长课程 9-12节
('CS118', '机器学习导论', '李飞飞', '专业课', 4, '周二 9-12节 (19:00-22:40)', '人工智能实验室', 50, 48);

INSERT INTO courses (course_code, name, instructor, course_type, credits, schedule, location, max_students, current_students) VALUES
('CS104', '数据结构与算法', '严蔚敏', '专业课', 4, '周三 3-4节 (10:00-11:40)', '教学楼A-201', 80, 75),
('CS105', '计算机网络', '谢希仁', '专业课', 3, '周三 5-6节 (14:00-15:40)', '教学楼A-202', 80, 20),
-- 新增周三晚间课程 9-10节
('GE108', '茶文化鉴赏', '陆羽', '选修课', 2, '周三 9-10节 (19:00-20:40)', '茶艺教室', 40, 35),
-- 新增周三晚间课程 11-12节
('PE005', '夜跑与体能训练', '博尔特', '体育课', 1, '周三 11-12节 (21:00-22:40)', '体育场', 50, 20);

INSERT INTO courses (course_code, name, instructor, course_type, credits, schedule, location, max_students, current_students) VALUES
('CS106', '操作系统', 'Linus', '专业课', 4, '周四 1-2节 (08:00-09:40)', '实验楼C-101', 70, 65),
('PE002', '瑜伽入门', '郭晶晶', '体育课', 2, '周四 3-4节 (10:00-11:40)', '形体房', 25, 5),
-- 新增周四晚间长课程 9-12节
('CS119', '区块链技术', '中本聪', '专业课', 4, '周四 9-12节 (19:00-22:40)', '金融科技实验室', 60, 30),
-- 新增周四晚间课程 9-10节
('GE109', '演讲与口才', '董卿', '选修课', 2, '周四 9-10节 (19:00-20:40)', '报告厅2', 100, 85);

INSERT INTO courses (course_code, name, instructor, course_type, credits, schedule, location, max_students, current_students) VALUES
('CS107', '数据库原理', '王珊', '专业课', 3, '周五 3-4节 (10:00-11:40)', '教学楼B-501', 90, 88),
('GE103', '创新创业基础', '马云', '选修课', 1, '周五 7-8节 (16:00-17:40)', '报告厅', 300, 299),
-- 新增周五晚间课程 11-12节
('CS120', '网络安全', '凯文米特尼克', '专业课', 3, '周五 11-12节 (21:00-22:40)', '网络安全实验室', 40, 38),
-- 新增周五晚间长课程 9-12节
('GE110', '电影赏析', '李安', '选修课', 4, '周五 9-12节 (19:00-22:40)', '影院级放映厅', 150, 120);

-- 新增课程：时间冲突和满员的课程
INSERT INTO courses (course_code, name, instructor, course_type, credits, schedule, location, max_students, current_students) VALUES
-- 时间冲突的课程（周一1-2节，与CS101冲突）
('CS108', '离散数学', '李华', '专业课', 3, '周一 1-2节 (08:00-09:40)', '教学楼B-101', 60, 35),
-- 时间冲突的课程（周一3-4节，与PE001冲突）
('PE003', '足球基础', '梅西', '体育课', 2, '周一 3-4节 (10:00-11:40)', '体育场', 40, 25),
-- 时间冲突的课程（周三3-4节，与CS104冲突）
('CS109', '编译原理', '陈越', '专业课', 4, '周三 3-4节 (10:00-11:40)', '教学楼C-301', 50, 30),
-- 时间冲突的课程（周三5-6节，与CS105冲突）
('CS110', '软件工程', 'Martin', '专业课', 3, '周三 5-6节 (14:00-15:40)', '教学楼D-201', 70, 40),
-- 满员的课程（周一1-2节，已满员）
('CS111', '算法分析', '王晓东', '专业课', 3, '周一 1-2节 (08:00-09:40)', '实验楼A-101', 50, 50),
-- 满员的课程（周二1-2节，已满员，与CS102和CS103冲突）
('CS112', '计算机组成原理', '唐朔飞', '专业课', 4, '周二 1-2节 (08:00-09:40)', '教学楼E-201', 60, 60),
-- 满员的课程（周四1-2节，已满员，与CS106冲突）
('CS113', '人工智能导论', '吴恩达', '专业课', 3, '周四 1-2节 (08:00-09:40)', '实验楼B-301', 80, 80),
-- 长时间课程（周一1-4节，与1-2和3-4都冲突）
('CS114', '项目实践', '张教授', '专业课', 4, '周一 1-4节 (08:00-11:40)', '综合楼101', 40, 20),
-- 长时间课程（周五5-8节，与5-6和7-8都冲突）
('GE104', '学术写作', '王老师', '选修课', 2, '周五 5-8节 (14:00-17:40)', '文科楼A-101', 100, 45),
-- 正常课程（周三1-2节）
('GE105', '音乐欣赏', '周杰伦', '选修课', 2, '周三 1-2节 (08:00-09:40)', '艺术楼101', 60, 30),
-- 正常课程（周四5-6节）
('PE004', '羽毛球', '林丹', '体育课', 2, '周四 5-6节 (14:00-15:40)', '体育馆副馆', 30, 15),
-- 满员的长时间课程（周二5-8节）
('CS115', '大数据技术', '李教授', '专业课', 4, '周二 5-8节 (14:00-17:40)', '实验楼D-301', 40, 40),
-- 时间冲突的课程（周五3-4节，与CS107冲突）
('CS116', 'Web开发', '赵老师', '专业课', 3, '周五 3-4节 (10:00-11:40)', '实验楼E-201', 50, 28),
-- 时间冲突的课程（周一7-8节，与GE101冲突）
('GE106', '心理学导论', '弗洛伊德', '选修课', 2, '周一 7-8节 (14:00-15:40)', '文科楼C-201', 80, 42),
-- 新增晚间满员课程（周二11-12节）
('GE111', '红酒品鉴', '罗伯特帕克', '选修课', 2, '周二 11-12节 (21:00-22:40)', '餐饮实训中心', 30, 30);

INSERT INTO enrollments (student_id, course_id, semester) 
VALUES 
((SELECT id FROM users WHERE username='student'), (SELECT id FROM courses WHERE course_code='CS101'), '2024春季'),
((SELECT id FROM users WHERE username='student'), (SELECT id FROM courses WHERE course_code='CS102'), '2024春季');