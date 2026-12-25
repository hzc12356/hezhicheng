import tkinter as tk

root = tk.Tk()
root.title("任务1 基础窗口")
root.geometry("300x150")

# 组件
lab = tk.Label(root, text="这是 Label 标签")
ent = tk.Entry(root)
btn = tk.Button(root, text="按钮")

lab.pack(pady=5)
ent.pack(pady=5)
btn.pack(pady=5)

root.mainloop()
