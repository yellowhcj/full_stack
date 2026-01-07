cmake_minimum_required(VERSION 3.15)
project(CourseManagementApp VERSION 1.0.0 LANGUAGES CXX)

# 查找Python
find_package(Python COMPONENTS Interpreter REQUIRED)

# 设置Python脚本目录
set(SOURCE_DIR "${CMAKE_CURRENT_SOURCE_DIR}/src")

# 添加自定义目标来运行应用
add_custom_target(run_app
    COMMAND ${Python_EXECUTABLE} ${SOURCE_DIR}/main.py
    WORKING_DIRECTORY ${CMAKE_CURRENT_SOURCE_DIR}
    COMMENT "Running Course Management Application"
)

# 添加安装目标
install(FILES ${SOURCE_DIR}/main.py DESTINATION bin)
install(DIRECTORY ${SOURCE_DIR}/ DESTINATION src FILES_MATCHING PATTERN "*.py")

# 提供构建后运行的选项
add_custom_target(debug_run
    COMMAND ${Python_EXECUTABLE} -m debug ${SOURCE_DIR}/main.py
    WORKING_DIRECTORY ${CMAKE_CURRENT_SOURCE_DIR}
    COMMENT "Run application in debug mode"
)