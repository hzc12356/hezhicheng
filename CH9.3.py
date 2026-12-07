def fact_rec(n):
    if n == 1:
        return 1
    return n * fact_rec(n - 1)

def hanoi(n, A, B, C):
    if n == 1:
        print(f"盘子 1：{A} → {C}")
        return
    hanoi(n - 1, A, C, B)
    print(f"盘子 {n}：{A} → {C}")
    hanoi(n - 1, B, A, C)

print(fact_rec(5))
hanoi(3, "A", "B", "C")
