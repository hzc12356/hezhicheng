import csv
import json
import os
from pathlib import Path
from collections import Counter

def main():
    data = None
    fields = ["姓名", "语文", "数学", "英语"]

    while True:
        print("\n1.生成成绩  2.统计  3.筛选  4.JSON备份")
        print("5.JSON恢复  6.复制文件  7.统计目录  0.退出")

        choice = input("选择：")

        if choice == "1":
            data = [
                {"姓名": "张三", "语文": "85", "数学": "92", "英语": "78"},
                {"姓名": "李四", "语文": "56", "数学": "60", "英语": "55"},
                {"姓名": "王五", "语文": "90", "数学": "88", "英语": "95"}
            ]
            with open("students.csv", "w", encoding="utf-8-sig", newline="") as f:
                w = csv.DictWriter(f, fieldnames=fields)
                w.writeheader()
                w.writerows(data)
            print("已生成 students.csv")

        elif choice == "2":
            with open("students.csv", "r", encoding="utf-8-sig") as f:
                data = list(csv.DictReader(f))

            for subject in ["语文", "数学", "英语"]:
                scores = [float(x[subject]) for x in data]
                print(subject, "平均：", round(sum(scores)/len(scores), 2))

        elif choice == "3":
            subject = input("输入科目：")
            line = input("输入最低分数：")
            result = [
                x for x in data
                if float(x[subject]) >= float(line)
            ]
            print([x["姓名"] for x in result])

            with open("result.csv", "w", encoding="utf-8-sig", newline="") as f:
                w = csv.DictWriter(f, fieldnames=fields)
                w.writeheader()
                w.writerows(result)

        elif choice == "4":
            with open("data.json", "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print("JSON 备份完成")

        elif choice == "5":
            with open("data.json", "r", encoding="utf-8") as f:
                data = json.load(f)
            print("恢复成功：", data)

        elif choice == "6":
            src = input("源文件：")
            dst = input("目标文件：")
            with open(src, "rb") as f1, open(dst, "wb") as f2:
                f2.write(f1.read())
            print("大小一致：", os.path.getsize(src) == os.path.getsize(dst))

        elif choice == "7":
            path = input("输入目录：")
            count = Counter()
            total = 0

            for p in Path(path).rglob("*"):
                if p.is_file():
                    total += 1
                    count[p.suffix.lower() or "无扩展名"] += 1

            print("文件总数：", total)
            print("扩展名：", dict(count))

        elif choice == "0":
            break

if __name__ == "__main__":
    main()
