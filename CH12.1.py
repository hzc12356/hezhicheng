import csv

# 写入 CSV
def write_csv(path, data, fields):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(data)

# 读取 CSV
def read_csv(path):
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

# 统计某列
def stat(data, col):
    scores = [float(x[col]) for x in data]
    return {
        "人数": len(scores),
        "平均": round(sum(scores) / len(scores), 2),
        "最大": max(scores),
        "最小": min(scores)
    }

# 筛选
def filter_data(data, condition):
    return [x for x in data if condition(x)]

# 测试
if __name__ == "__main__":
    data = [
        {"姓名": "张三", "数学": "92"},
        {"姓名": "李四", "数学": "56"},
        {"姓名": "王五", "数学": "88"}
    ]
    fields = ["姓名", "数学"]

    write_csv("students.csv", data, fields)
    result = read_csv("students.csv")

    print(stat(result, "数学"))
    print(filter_data(result, lambda x: float(x["数学"]) >= 60))
