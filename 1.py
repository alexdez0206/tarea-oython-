def main():
	"""Lee un número del usuario y reporta si es positivo, negativo o cero."""
	entrada = input("Ingresa un número: ")
	try:
		num = float(entrada)
	except ValueError:
		print("Entrada no válida. Por favor ingresa un número.")
		return

	if num > 0:
		print("El número es positivo.")
	elif num < 0:
		print("El número es negativo.")
	else:
		print("El número es cero.")


if __name__ == "__main__":
	main()

