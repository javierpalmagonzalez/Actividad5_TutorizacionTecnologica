while True:
    print("\n--- CALCULADORA ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "5":
        print("¡Hasta luego!")
        break

    if opcion not in ("1", "2", "3", "4"):
        print("Opción no válida. Inténtalo de nuevo.")
        continue

    try:
        numero1 = float(input("Introduce el primer número: "))
        numero2 = float(input("Introduce el segundo número: "))
    except ValueError:
        print("Debes introducir números válidos.")
        continue

    if opcion == "1":
        resultado = numero1 + numero2
        print(f"Resultado: {resultado}")
    elif opcion == "2":
        resultado = numero1 - numero2
        print(f"Resultado: {resultado}")
    elif opcion == "3":
        resultado = numero1 * numero2
        print(f"Resultado: {resultado}")
    elif opcion == "4":
        if numero2 == 0:
            print("No se puede dividir entre cero.")
        else:
            resultado = numero1 / numero2
            print(f"Resultado: {resultado}")
