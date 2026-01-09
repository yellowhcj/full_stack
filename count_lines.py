# 创建 count_lines.py 在项目根目录
import os

def count_lines():
    total = 0
    for root, _, files in os.walk("d:\\learn\\Database System\\full_stack"):
        for file in files:
            if file.endswith(('.py', '.sql')):
                try:
                    with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                        total += len(f.readlines())
                except:
                    pass
    print(f"Total lines: {total}")

if __name__ == "__main__":
    count_lines()