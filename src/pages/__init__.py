"""
页面模块包
"""
from .dashboard import DashboardPage
from .courses import CoursesPage
from .timetable import TimetablePage
from .grades import GradesPage
from .classmates import ClassmatesPage
from .settings import SettingsPage
from .help import HelpPage

__all__ = [
    'DashboardPage',
    'CoursesPage', 
    'TimetablePage',
    'GradesPage',
    'ClassmatesPage',
    'SettingsPage',
    'HelpPage'
]