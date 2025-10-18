letra = input("Ingresa una letra: ")
letra = letra.strip().lower()

if letra in "aeiou":
    print("La letra es una vocal.")
else:
    print("La letra es una consonante.")
