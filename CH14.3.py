import tkinter as tk

def show_msg():
    # 回调：获取输入框内容，设置标签文字
    text = entry.get()
    label_res.config(text=f"你输入的：{text}")

root = tk.Tk()
root.title("任务3 读取输入")
root.geometry("300x150")

tk.Label(root, text="请输入：").pack()
entry = tk.Entry(root)
entry.pack()
btn = tk.Button(root, text="点击显示", command=show_msg)
btn.pack(pady=5)
label_res = tk.Label(root, text="等待输入", fg="blue")
label_res.pack()

root.mainloop()
