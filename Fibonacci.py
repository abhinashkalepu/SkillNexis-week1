n = int(input("Enter number of terms: "))

if n <= 0:
    print("Please enter a positive integer.")
else:
    a, b = 0, 1
    print("Fibonacci sequence:", end=" ")
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()