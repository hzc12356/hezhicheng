# task4.py
src_name = "test.txt"
dst_name = "test_copy.txt"

# 复制
with open(src_name, "r", encoding="utf-8") as src:
    content = src.read()
with open(dst_name, "w", encoding="utf-8") as dst:
    dst.write(content)

# 比较
with open(src_name, "r", encoding="utf-8") as f1, open(dst_name, "r", encoding="utf-8") as f2:
    if f1.read() == f2.read():
        print("两个文件内容相同")
    else:
        print("两个文件内容不一样")
