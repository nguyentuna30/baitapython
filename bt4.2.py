S = input('Nhap chuoi: ')
for ch in S:
    if ch not in [' ', '\t']:  # bỏ qua space và tab
        print(ch)
