# task4.py

def average(numbers):
    total = 0
    for num in numbers:
        total = total + num

    avg = total / len(numbers)
    return avg


if __name__ == "__main__":
    data = [80, 90, 100]
    result = average(data)
    print("平均值：", result)
