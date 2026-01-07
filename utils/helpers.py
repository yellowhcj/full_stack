import hashlib
import bcrypt
from datetime import datetime, timedelta


class PasswordHelper:
    """密码辅助类"""
    
    @staticmethod
    def hash_password(password: str) -> str:
        """哈希密码"""
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode(), salt).decode()
    
    @staticmethod
    def verify_password(password: str, hashed: str) -> bool:
        """验证密码"""
        return bcrypt.checkpw(password.encode(), hashed.encode())


class DateHelper:
    """日期辅助类"""
    
    @staticmethod
    def get_current_semester() -> str:
        """获取当前学期"""
        now = datetime.now()
        year = now.year
        month = now.month
        
        if month >= 2 and month <= 7:
            return f"{year}春季"
        else:
            return f"{year}秋季"
    
    @staticmethod
    def format_date(date: datetime, format_str: str = "%Y-%m-%d %H:%M:%S") -> str:
        """格式化日期"""
        return date.strftime(format_str)
    
    @staticmethod
    def parse_date(date_str: str, format_str: str = "%Y-%m-%d %H:%M:%S") -> datetime:
        """解析日期字符串"""
        return datetime.strptime(date_str, format_str)


class ValidationHelper:
    """验证辅助类"""
    
    @staticmethod
    def is_valid_email(email: str) -> bool:
        """验证邮箱格式"""
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def is_valid_phone(phone: str) -> bool:
        """验证手机号格式"""
        import re
        pattern = r'^1[3-9]\d{9}$'
        return bool(re.match(pattern, phone))
    
    @staticmethod
    def is_valid_student_id(student_id: str) -> bool:
        """验证学号格式"""
        import re
        pattern = r'^\d{8,12}$'
        return bool(re.match(pattern, student_id))