name = input("姓名：")
age = int(input("年龄："))
major = input("专业：")
score = float(input("成绩："))

print("-" * 40)
print(f"{'姓名':<8}{'年龄':<8}{'专业':<12}{'成绩':<8}")
print(f"{name:<8}{age:<8}{major:<12}{score:<8.2f}")
print("-" * 40)
