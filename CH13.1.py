# task1.py
def calc_divide(a, b):
    """除法运算，捕获除零异常"""
    try:
        result = a / b
        print(f"除法结果：{result}")
        return result
    except ZeroDivisionError:
        print("错误：除数不能为 0！")
        return None


def convert_to_int(text):
    """字符串转整数，捕获类型转换异常"""
    try:
        num = int(text)
        print(f"转换成功：{num}")
        return num
    except ValueError:
        print(f"错误：'{text}' 无法转换为整数！")
        return None


def read_file(file_path):
    """读取文件，捕获文件不存在异常"""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        print("文件读取成功：")
        print(content)
        return content
    except FileNotFoundError:
        print(f"错误：文件 {file_path} 不存在！")
        return None


# 测试调用
if __name__ == "__main__":
    print("===== 测试除零 =====")
    calc_divide(10, 0)
    calc_divide(10, 2)

    print("\n===== 测试类型转换 =====")
    convert_to_int("123")
    convert_to_int("abc")

    print("\n===== 测试文件读取 =====")
    read_file("test.txt")
