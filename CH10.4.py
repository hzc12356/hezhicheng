class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    # __str__：print 对象时自动调用，定制显示
    def __str__(self):
        return f"书名：《{self.title}》，页数：{self.pages}"

    # __len__：len() 函数调用时触发
    def __len__(self):
        return self.pages


b = Book("Python基础", 256)
print(b)
print("页数 =", len(b))
