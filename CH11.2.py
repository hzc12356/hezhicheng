# task2.py
filename = "test.txt"
line_num = 0
char_num = 0
word_num = 0

with open(filename, "r", encoding="utf-8") as f:
    for line in f:
        line_num += 1
        char_num += len(line)
        word_num += len(line.split())

print(f"行数：{line_num}")
print(f"字符数（含换行）：{char_num}")
print(f"单词数（空白分隔）：{word_num}")
