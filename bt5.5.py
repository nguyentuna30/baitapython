# ===== Module chức năng =====

def sort_list(lst):
    """Hàm sắp xếp danh sách tăng dần"""
    return sorted(lst)

def find_max(lst):
    """Hàm tìm phần tử lớn nhất"""
    return max(lst)

def find_min(lst):
    """Hàm tìm phần tử nhỏ nhất"""
    return min(lst)

# ===== Chương trình chính =====

# Nhập số lượng phần tử
n = int(input("Nhập số lượng phần tử của list: "))

lst = []  # List rỗng

# Nhập giá trị cho list
for i in range(n):
    value = float(input(f"Nhập phần tử thứ {i+1}: "))
    lst.append(value)

# Gọi các hàm xử lý
sorted_list = sort_list(lst)
max_value = find_max(lst)
min_value = find_min(lst)

print("\nDanh sách đã nhập:", lst)
print("Danh sách sau khi sắp xếp:", sorted_list)
print("Phần tử lớn nhất:", max_value)
print("Phần tử nhỏ nhất:", min_value)
