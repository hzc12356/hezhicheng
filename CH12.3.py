import os

def copy_file(src, dst):
    with open(src, "rb") as f1, open(dst, "wb") as f2:
        f2.write(f1.read())

    print("源大小：", os.path.getsize(src))
    print("目标大小：", os.path.getsize(dst))
    print("大小一致：", os.path.getsize(src) == os.path.getsize(dst))

# 测试
copy_file("a.jpg", "b.jpg")
