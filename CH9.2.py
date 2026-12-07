def demo(a, b=10, *args, **kwargs):
    print(f"a={a}, b={b}")
    print("可变位置参数 args：", args)
    print("可变关键字参数 kwargs：", kwargs)

demo(1)
demo(1, 20, 3, 4, name="tom", age=18)
demo(a=100, b=200)
