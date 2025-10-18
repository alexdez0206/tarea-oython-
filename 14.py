n = int(input("Generar Fibonacci hasta: "))

a, b = 0, 1
while a <= n:
    print(a)
    a, b = b, a + b
