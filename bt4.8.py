s = input('Nhập dãy từ: ').split()
max_len = max(len(tu) for tu in s)

print('Các từ có độ dài lớn nhất:')
for tu in s:
    if len(tu) == max_len:
        print(tu)
