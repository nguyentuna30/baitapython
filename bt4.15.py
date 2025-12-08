chuoi = input("Nhập các từ tiếng Anh, cách nhau bởi dấu cách: ")
tu = chuoi.split()
tu.sort()

print("Các từ theo thứ tự từ điển:")
for x in tu:
    print(x)
