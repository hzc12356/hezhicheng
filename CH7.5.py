msg = input("输入文本：")
op = input("1加密  2解密，请选择：")
offset = 3
if op == '2':
    offset = -3

result = ""
for ch in msg:
    if ch.islower():
        result += chr((ord(ch) - ord('a') + offset) % 26 + ord('a'))
    elif ch.isupper():
        result += chr((ord(ch) - ord('A') + offset) % 26 + ord('A'))
    else:
        result += ch
print("输出结果：", result)
