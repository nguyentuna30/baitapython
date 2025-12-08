import tkinter as tk

root = tk.Tk()
root.title("Thông tin cá nhân")
root.geometry("350x200")

# ----- Nội dung thông tin -----
tk.Label(root, text="Họ tên: Nguyễn Văn A", font=("Arial", 12)).pack(anchor='w', padx=10, pady=5)
tk.Label(root, text="Ngày sinh: 01/01/2000", font=("Arial", 12)).pack(anchor='w', padx=10, pady=5)
tk.Label(root, text="MSSV: 123456789", font=("Arial", 12)).pack(anchor='w', padx=10, pady=5)
tk.Label(root, text="Ngành học: Công nghệ thông tin", font=("Arial", 12)).pack(anchor='w', padx=10, pady=5)

root.mainloop()
