total = 0.0
count = 0

while total <= 100:
    n = float(input("Ingresa un número: "))
    total += n
    count += 1

print(f"Suma final: {total}")
print(f"Se ingresaron {count} números.")
