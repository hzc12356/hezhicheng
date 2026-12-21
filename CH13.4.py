# task4.py

def average(numbers):
    total = 0
    for num in numbers:
        total = total + num

    # 错误：应该除以列表长度，却写成了固定值 2
    avg = total / 2
    return avg


if __name__ == "__main__":
    data = [80, 90, 100]
    result = average(data)
    print("平均值：", result)
