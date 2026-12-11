class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def __str__(self):
        return f"姓名：{self.name}，成绩：{self.score}"


class ScoreManager:
    def __init__(self):
        self.stu_list = []

    def add_student(self, stu):
        self.stu_list.append(stu)

    def show_all(self):
        for s in self.stu_list:
            print(s)

    def get_average(self):
        total = sum(s.score for s in self.stu_list)
        return total / len(self.stu_list)


# 测试
mgr = ScoreManager()
mgr.add_student(Student("张三", 85))
mgr.add_student(Student("李四", 92))
mgr.add_student(Student("王五", 78))
mgr.show_all()
print(f"平均分：{mgr.get_average():.2f}")
