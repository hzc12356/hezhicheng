import re
text = open("data/02_混合文本.txt", encoding="utf-8").read()

numbers = re.findall(r"[0-9]+(?:\.[0-9]+)?", text)          # 含 1.2 这类小数
words   = re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", text)
dates   = re.findall(r"[0-9]{4}(?:-[0-9]{1,2}-[0-9]{1,2}|/[0-9]{1,2}/[0-9]{1,2}|年[0-9]{1,2}月[0-9]{1,2}日)", text)
times   = re.findall(r"(?<![0-9:])[0-9]{1,2}:[0-9]{2}(?![0-9:])", text)   # 前后加断言防误抓
