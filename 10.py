precio = float(input("Ingresa el precio del artículo: "))
porcentaje = float(input("Ingresa el porcentaje de descuento (por ejemplo 20 para 20%): "))

precio_final = precio * (1 - porcentaje / 100)

print(f"Precio después del descuento: {precio_final:.2f}")
