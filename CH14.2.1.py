import tkinter as tk
root = tk.Tk()
root.title("pack 布局")
root.geometry("250x180")

tk.Label(root, text="A").pack()
tk.Label(root, text="B").pack()
tk.Label(root, text="C").pack()

root.mainloop()
