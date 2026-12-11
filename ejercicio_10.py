import re

cadena = input("Introduce una cadena de texto: ")

numeros = re.findall(r"\d+", cadena)
numeros = [int(numero) for numero in numeros]

print(f"Números encontrados: {numeros}")
print(f"Suma: {sum(numeros)}")
