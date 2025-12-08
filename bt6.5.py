class py_solution:
    def reverse_words(self, s):
        return ' '.join(reversed(s.split()))
        

# Ví dụ
obj = py_solution()
print(obj.reverse_words("hello .py"))
