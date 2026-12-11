numeros = []

for i in range(5):
    numero = float(input(f"Introduce el número {i + 1}: "))
    numeros.append(numero)

print(f"El número máximo es: {max(numeros)}")
print(f"El número mínimo es: {min(numeros)}")
