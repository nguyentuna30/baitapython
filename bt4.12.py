ds = input('Nhập chuỗi: ').split()
if '123' in ds:         # kiểm tra có tồn tại '123' không trước khi xóa
    ds.remove('123')    # xóa phần tử có giá trị '123'

print('Danh sách sau khi xóa:')
for ch in ds:
    print(ch)
