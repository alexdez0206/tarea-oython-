def main():
    """Lee un número del usuario y muestra si es par o impar."""
    entrada = input("Ingresa un número entero: ")
    num = int(entrada)

    if num % 2 == 0:
        print("El número es par.")
    else:
        print("El número es impar.")

if __name__ == "__main__": 
    main()
