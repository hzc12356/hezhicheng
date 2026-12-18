from pathlib import Path
from collections import Counter

def scan_dir(path):
    count = Counter()
    total = 0

    for p in Path(path).rglob("*"):
        if p.is_file():
            total += 1
            ext = p.suffix.lower() or "无扩展名"
            count[ext] += 1

    print("文件总数：", total)
    print("扩展名分布：", dict(count))

# 测试
scan_dir(".")
