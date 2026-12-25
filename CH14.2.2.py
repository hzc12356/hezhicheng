import tkinter as tk
root = tk.Tk()
root.title("grid 布局")
root.geometry("250x180")

tk.Label(root, text="A").grid(row=0, column=0, padx=10, pady=10)
tk.Label(root, text="B").grid(row=0, column=1, padx=10, pady=10)
tk.Label(root, text="C").grid(row=1, column=0, padx=10, pady=10)

root.mainloop()
