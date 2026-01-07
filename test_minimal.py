import sys
print("Python executable:", sys.executable)
print("Python version:", sys.version)
print("Python prefix:", sys.prefix)

# 打印当前PATH
print("\nCurrent PATH:")
for path in sys.path:
    print(f"  {path}")

# 尝试导入PySide6
try:
    import PySide6
    print(f"\nPySide6 found at: {PySide6.__file__}")
    print(f"PySide6 version: {PySide6.__version__}")
    
    # 检查PySide6目录
    import os
    pyside_dir = os.path.dirname(PySide6.__file__)
    print(f"PySide6 directory: {pyside_dir}")
    
    # 列出PySide6目录中的文件
    print("\nFiles in PySide6 directory:")
    for file in sorted(os.listdir(pyside_dir)):
        if file.endswith('.dll') or file.endswith('.pyd'):
            file_path = os.path.join(pyside_dir, file)
            try:
                size = os.path.getsize(file_path)
                print(f"  {file}: {size} bytes")
            except:
                print(f"  {file}: (无法获取大小)")
except Exception as e:
    print(f"\nFailed to import PySide6: {e}")
    import traceback
    traceback.print_exc()