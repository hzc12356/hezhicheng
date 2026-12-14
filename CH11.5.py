# task5_with_demo.py
filename = "demo.txt"
with open(filename, "w", encoding="utf-8") as f:
    f.write("测试 with 自动关闭")
    print("在 with 块内部：", f.closed)  # False，文件打开中
print("离开 with 块之后：", f.closed)     # True，自动关闭

