# ===== Module: Hàm tìm kiếm tuyến tính =====

def Sequential_Search(dlist, item):
    pos = 0          # vị trí bắt đầu
    found = False    # trạng thái tìm thấy

    # Lặp cho đến hết danh sách hoặc tìm thấy
    while pos < len(dlist) and not found:
        if dlist[pos] == item:
            found = True
        else:
            pos += 1

    if found:
        return True, pos  # pos tính từ 0
    else:
        return False, -1  # không tìm thấy


# ===== Chương trình chính =====

# Nhập số lượng phần tử
n = int(input("Nhập số lượng phần tử n: "))

# Nhập danh sách
dlist = []
for i in range(n):
    value = int(input(f"Nhập phần tử thứ {i+1}: "))
    dlist.append(value)

# Nhập phần tử cần tìm
item = int(input("Nhập giá trị item cần tìm: "))

# Gọi hàm tìm kiếm
found, pos = Sequential_Search(dlist, item)

# Xuất kết quả
print("\nDanh sách:", dlist)

if found:
    print(f"==> Tìm thấy {item} tại vị trí index = {pos}")
else:
    print(f"==> Không tìm thấy phần tử {item} trong danh sách")
