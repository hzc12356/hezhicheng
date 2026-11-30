s = input("请输入原字符串：")

sub = input("输入要查找的子串：")
pos = s.find(sub)
if pos != -1:
    print(f"子串首次位置：{pos}")
else:
    print("未找到该子串")

new_sub = input("输入替换成的新子串：")
s_replace = s.replace(sub, new_sub)
print("替换后：", s_replace)

split_mark = input("输入分割符号：")
lst = s.split(split_mark)
print("分割列表：", lst)

join_mark = input("输入连接符：")
res = join_mark.join(lst)
print("重新连接：", res)
