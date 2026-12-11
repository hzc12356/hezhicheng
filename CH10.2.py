# 父类
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"我是 {self.name}")

# 子类继承父类，复用代码；重写同名方法
class Student(Person):
    def introduce(self):
        print(f"我是学生 {self.name}")

# 测试
s = Student("小红")
s.introduce()
