import threading
import tkinter as tk
import random
import time

root = tk.Tk()
root.withdraw()


def boom():
    syw = tk.Toplevel(root)
    #窗口的长度
    a = syw.winfo_screenwidth()
    #窗口的高度（像素）
    b = syw.winfo_screenheight()
    ra_a = random.randint(0, a)
    ra_b = random.randrange(0, b)

    syw.title("在那里过活好吗    我好想你")
    syw.geometry("248x58"+"+"+str(ra_a)+"+"+str(ra_b))
    tk.Label(syw,text="天天开心按时吃饭哦",bg="pink",fg="white",font=("宋体",18),width=20,height=4).pack()

# 多个弹框：用 after 定时创建，避免线程与 Tk 冲突
for i in range(100):
    root.after(i*100, boom)

root.mainloop()