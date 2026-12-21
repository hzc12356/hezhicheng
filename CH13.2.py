# task2.py

# 自定义异常
class AgeError(Exception):
    """年龄不合法时抛出的异常"""
    def __init__(self, age):
        self.age = age
        super().__init__(f"年龄非法：{age}，年龄必须在 0~150 之间")


def check_age(age):
    """检查年龄是否合法"""
    if age < 0 or age > 150:
        # raise 主动抛出自定义异常
        raise AgeError(age)
    print(f"年龄 {age} 合法")
    return age


def demo_else_finally():
    print("===== 正常情况 =====")
    try:
        age = check_age(18)
    except AgeError as e:
        print("捕获到自定义异常：", e)
    else:
        # 没有发生异常时执行
        print("else：没有异常，年龄检查通过")
    finally:
        # 无论是否发生异常都会执行
        print("finally：检查结束")

    print("\n===== 异常情况 =====")
    try:
        age = check_age(200)
    except AgeError as e:
        print("捕获到自定义异常：", e)
    else:
        print("else：没有异常，年龄检查通过")
    finally:
        print("finally：检查结束")


if __name__ == "__main__":
    demo_else_finally()
