total = 0

while True:
    n = float(input("Ingresa un número (número negativo para finalizar): "))
    if n < 0:
        break
    total += n

print("Suma total de los números ingresados:", total)
