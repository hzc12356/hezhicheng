import tkinter as tk

def c_to_f():
    try:
        c = float(entry_c.get())
        f = c * 1.8 + 32
        lab_f.config(text=f"华氏度 = {f:.2f} °F")
    except ValueError:
        lab_f.config(text="温度输入错误")

root = tk.Tk()
root.title("温度转换")
root.geometry("300x150")

tk.Label(root, text="摄氏度：").grid(row=0, column=0, padx=5, pady=5)
entry_c = tk.Entry(root)
entry_c.grid(row=0, column=1)

tk.Button(root, text="转换", command=c_to_f).grid(row=1, column=0, columnspan=2, pady=5)
lab_f = tk.Label(root, text="结果")
lab_f.grid(row=2, column=0, columnspan=2)

root.mainloop()
