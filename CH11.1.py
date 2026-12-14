# task1.py
filename = "test.txt"
# 写入
with open(filename, "w", encoding="utf-8") as f:
    f.writelines(["第一行内容\n", "第二行 Python 文件操作\n", "第三行 with 测试\n"])

# 读取输出
with open(filename, "r", encoding="utf-8") as f:
    data = f.read()
print("文件内容：")
print(data)
