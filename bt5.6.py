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

def find_max_index(lst):
    """Hàm tìm vị trí phần tử lớn nhất"""
    max_value = max(lst)
    return lst.index(max_value)

def find_min_index(lst):
    """Hàm tìm vị trí phần tử nhỏ nhất"""
    min_value = min(lst)
    return lst.index(min_value)

# ===== Chương trình chính =====

# Nhập số lượng phần tử
n = int(input("Nhập số lượng phần tử của list: "))

lst = []  # List rỗng

# Nhập giá trị cho list
for i in range(n):
    value = float(input(f"Nhập phần tử thứ {i+1}: "))
    lst.append(value)

# Xử lý
sorted_list = sort_list(lst)
max_value = find_max(lst)
min_value = find_min(lst)
max_pos = find_max_index(lst)
min_pos = find_min_index(lst)

# Xuất kết quả
print("\nDanh sách đã nhập:", lst)
print("Danh sách sau khi sắp xếp:", sorted_list)
print("Phần tử lớn nhất:", max_value, "ở vị trí:", max_pos)
print("Phần tử nhỏ nhất:", min_value, "ở vị trí:", min_pos)
