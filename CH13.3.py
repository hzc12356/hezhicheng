# task3.py

def divide(a, b):
    # assert 断言：条件不成立时抛出 AssertionError
    assert b != 0, "除数不能为 0"
    return a / b


def test_assert():
    print("测试正常除法：")
    result = divide(10, 2)
    assert result == 5, f"期望 5，实际得到 {result}"
    print("断言通过，结果为：", result)

    print("\n测试除数为 0：")
    try:
        divide(10, 0)
    except AssertionError as e:
        print("断言失败：", e)


if __name__ == "__main__":
    test_assert()
