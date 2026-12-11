numero1 = float(input("Introduce el primer número: "))
numero2 = float(input("Introduce el segundo número: "))

print(f"Multiplicación: {numero1 * numero2}")
print(f"Suma: {numero1 + numero2}")
print(f"Resta: {numero1 - numero2}")

if numero2 != 0:
    print(f"División: {numero1 / numero2}")
else:
    print("División: no se puede dividir entre cero")
