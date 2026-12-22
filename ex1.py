import tkinter as tk
from tkinter import messagebox


def on_click():
    name = entry.get() or "世界"
    label.config(text=f"你好,{name}!")
    messagebox.showinfo("提示", f"Hello, {name}!")


root = tk.Tk()
 
root.title("我的第一个图形界面")
root.geometry("360x200")

label = tk.Label(root, text="请输入名字:", font=("Arial", 14))
label.pack(pady=15)

entry = tk.Entry(root, font=("Arial", 12))
entry.pack(pady=5)

button = tk.Button(root, text="点我", command=on_click)
button.pack(pady=15)

root.mainloop()
