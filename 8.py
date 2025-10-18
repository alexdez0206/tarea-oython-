from datetime import date

year = int(input("Ingresa tu año de nacimiento: "))
current = date.today().year

if 1900 < year < current:
    print("Año de nacimiento válido.")
else:
    print("Año de nacimiento no válido.")