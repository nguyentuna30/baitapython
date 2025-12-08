Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
n1=int(input("enter n1 value"))
enter n1 value
Traceback (most recent call last):
  File "<pyshell#0>", line 1, in <module>
    n1=int(input("enter n1 value"))
ValueError: invalid literal for int() with base 10: ''
n2=int(input("enter n2 value"))
enter n2 value
Traceback (most recent call last):
  File "<pyshell#1>", line 1, in <module>
    n2=int(input("enter n2 value"))
ValueError: invalid literal for int() with base 10: ''
if n1>n2:
    print("n1 is big")
...     else:
...         
SyntaxError: invalid syntax
>>> print("n2 is big")
n2 is big
>>> 
>>> try:
...     n1 = int(input("enter n1 value: "))
...     n2 = int(input("enter n2 value: "))
... 
...     if n1 > n2:
...         print("n1 is big")
...     else:
...         print("n2 is big")
... 
... except ValueError:
...     print("Vui lòng nhập số nguyên hợp lệ!")
... 
enter n1 value: 1
enter n2 value: 3
n2 is big
>>> 
...     n1 = int(input("enter n1 value: "))
...     n2 = int(input("enter n2 value: "))
... 
...     if n1 > n2:
...         print("n1 is big")
...     else:
...         print("n2 is big")
...         
SyntaxError: unexpected indent
>>> try:
...     n1 = int(input("enter n1 value: "))
...     n2 = int(input("enter n2 value: "))
... 
...     if n1 > n2:
...         print("n1 is big")
...     else:
...         print("n2 is big")
... 
... except ValueError:
...     print("Vui lòng nhập số nguyên hợp lệ!")
... 
enter n1 value: 3
enter n2 value: 2
n1 is big
