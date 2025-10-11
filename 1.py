def main():
	"""Lee un número del usuario y reporta si es positivo, negativo o cero."""
	entrada = input("Ingresa un número: ")
	num = float(entrada)
 
	if num > 0:
		print("El número es positivo.")
	elif num < 0:
		print("El número es negativo.")
	else:
		print("El número es cero.")


if __name__ == "__main__":
	main()

