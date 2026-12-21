# test_task5.py
import unittest


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("除数不能为 0")
    return a / b


def is_even(n):
    return n % 2 == 0


def get_max(numbers):
    if not numbers:
        raise ValueError("列表不能为空")
    return max(numbers)


class TestFunctions(unittest.TestCase):
    def test_divide_normal(self):
        """测试正常除法"""
        self.assertEqual(divide(10, 2), 5)

    def test_divide_zero(self):
        """测试除数为 0 时是否抛出异常"""
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    def test_is_even(self):
        """测试奇偶判断"""
        self.assertTrue(is_even(4))
        self.assertFalse(is_even(5))

    def test_get_max(self):
        """测试求最大值"""
        self.assertEqual(get_max([3, 8, 2, 10]), 10)

    def test_get_max_empty(self):
        """测试空列表是否抛出异常"""
        with self.assertRaises(ValueError):
            get_max([])


if __name__ == "__main__":
    unittest.main()
