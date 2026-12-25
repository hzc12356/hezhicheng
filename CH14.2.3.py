import tkinter as tk
root = tk.Tk()
root.title("place 布局")
root.geometry("250x180")

tk.Label(root, text="A").place(x=20, y=20)
tk.Label(root, text="B").place(x=100, y=60)
tk.Label(root, text="C").place(x=160, y=100)

root.mainloop()
