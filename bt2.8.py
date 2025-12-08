a, b = 1, 2
total = 0

print("Fibonacci series:")

while a < 4000000:
    print(a, end=" ")

    if a % 2 == 0:
        total += a

    a, b = b, a + b

print("\nTổng các số chẵn trong dãy Fibonacci:", total)
