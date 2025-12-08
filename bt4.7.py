s = input('Nhập chuỗi: ')
kq = ''

for ch in s:
    if not ch.isdigit():   # nếu không phải chữ số thì giữ lại
        kq += ch

print('Chuỗi mới:', kq)
