import re, csv

PHONE  = r"^1[3-9][0-9]{9}$"
EMAIL  = r"^[A-Za-z0-9_%+-]+(?:\.[A-Za-z0-9_%+-]+)*@(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+[A-Za-z]{2,}$"
IDCARD = r"^[1-9][0-9]{5}(?:19|20)[0-9]{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12][0-9]|3[01])[0-9]{3}[0-9Xx]$"

WEIGHT = [7,9,10,5,8,4,2,1,6,3,7,9,10,5,8,4,2]   # GB 11643 加权因子
CHECK  = "10X98765432"
PATTERNS = {"手机号": PHONE, "邮箱": EMAIL, "身份证号": IDCARD}

def id_checksum_ok(s):
    return CHECK[sum(int(c)*WEIGHT[i] for i, c in enumerate(s[:17])) % 11] == s[17].upper()

def judge(kind, value):
    fmt = re.match(PATTERNS[kind], value) is not None
    if not fmt: return "不通过", "-"
    if kind == "身份证号":
        return ("通过", "通过") if id_checksum_ok(value) else ("通过", "错误")
    return "通过", "-"

with open("data/01_待验证清单.csv", encoding="utf-8-sig", newline="") as f:
    for r in csv.DictReader(f):
        print(r["序号"], r["类型"], r["取值"], *judge(r["类型"], r["取值"]))

