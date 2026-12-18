import json

def save_json(obj, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

# 测试
data = [{"姓名": "张三", "成绩": [85, 92]}]
save_json(data, "data.json")
print(load_json("data.json"))
