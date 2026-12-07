def log_decorator(func):
    def wrapper(*args, **kwargs):
        print("===== 函数执行前 =====")
        ret = func(*args, **kwargs)
        print("===== 函数执行后 =====")
        return ret
    return wrapper

@log_decorator
def hello(name):
    print(f"hello, {name}")

hello("小明")
