import re

passwords = input("Nhập danh sách mật khẩu, cách nhau bởi dấu phẩy: ").split(',')
valid = []

for pwd in passwords:
    pwd = pwd.strip()  # Bỏ khoảng trắng

    if len(pwd) < 6 or len(pwd) > 12:
        continue
    if not re.search("[a-z]", pwd):
        continue
    if not re.search("[A-Z]", pwd):
        continue
    if not re.search("[0-9]", pwd):
        continue
    if not re.search("[$#@]", pwd):
        continue

    valid.append(pwd)

print("Mật khẩu hợp lệ:", ",".join(valid))
