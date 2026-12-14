# task5.py
with open("test.txt", "r", encoding="utf-8") as f:
    print("在with代码块内，文件关闭状态：", f.closed)
# 退出缩进块，自动关闭
print("离开with代码块后，文件关闭状态：", f.closed)

