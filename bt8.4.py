from tkinter import *

# a) Tạo cửa sổ window form
window = Tk()
window.title("Welcome to LikeGeeks app")
window.geometry('350x200')

# b) Thêm một widget Label vào window
lbl = Label(window, text="Hello")
lbl.grid(column=0, row=0)

# c) Xây dựng phương thức xử lý sự kiện khi bấm button
def clicked():
    lbl.configure(text="Button was clicked !!!")

# Button có đổi màu nền (bg) và màu chữ (fg)
btn = Button(window, text="Click Me", command=clicked, bg="lightblue", fg="red")
btn.grid(column=1, row=0)

# Chạy vòng lặp giao diện
window.mainloop()
