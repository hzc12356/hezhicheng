class Person:
    def do_something(self):
        pass

# 子类1
class Student(Person):
    def do_something(self):
        print("学生：看书学习")

# 子类2
class Teacher(Person):
    def do_something(self):
        print("老师：上课讲课")

# 同一个函数，接收不同子类对象，产生不同效果 → 多态
def action(p):
    p.do_something()

stu = Student()
tea = Teacher()
action(stu)
action(tea)
