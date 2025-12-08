class py_solution:
    def roman_to_int(self, s):
        rom_val = {
            'I': 1, 'V': 5, 'X': 10,
            'L': 50, 'C': 100, 'D': 500, 'M': 1000
        }
        int_val = 0

        for i in range(len(s)):
            if i > 0 and rom_val[s[i]] > rom_val[s[i - 1]]:
                int_val += rom_val[s[i]] - 2 * rom_val[s[i - 1]]
            else:
                int_val += rom_val[s[i]]
        return int_val


# Ví dụ chạy giống flowchart
obj = py_solution()
print(obj.roman_to_int("MMMM"))
print(obj.roman_to_int("MMCMlXXXVII"))  # (Nếu viết đúng là "MMCMLXXXVII")
print(obj.roman_to_int("C"))
