# 类：描述账户共性；对象是实例，__init__初始化
class BankAccount:
    def __init__(self, name, balance):
        self.name = name      # 户主
        self.balance = balance # 余额

    def deposit(self, money):
        # 存款方法
        self.balance += money
        print(f"存款成功，当前余额：{self.balance}")

    def show_info(self):
        print(f"户主：{self.name}，余额：{self.balance}")

# 创建对象测试
acc = BankAccount("小明", 1000)
acc.show_info()
acc.deposit(500)
