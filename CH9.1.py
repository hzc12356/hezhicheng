def get_max(a, b, c):
    return max(a, b, c)

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def factorial(n):
    res = 1
    for i in range(1, n+1):
        res *= i
    return res

def fib(n):
    # 返回前 n 项斐波那契
    if n <= 0:
        return []
    seq = [1, 1]
    if n == 1:
        return [1]
    for i in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq

# 测试
print(get_max(3, 9, 5))
print(is_prime(17))
print(factorial(5))
print(fib(6))
