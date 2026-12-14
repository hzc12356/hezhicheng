# task3.py
filename = "test.txt"
s = input("请输入追加的内容：")
with open(filename, "a", encoding="utf-8") as f:
    f.write(s + "\n")
print("追加成功")
