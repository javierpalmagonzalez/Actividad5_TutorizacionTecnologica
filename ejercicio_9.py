nombres = []

while True:
    nombre = input("Introduce un nombre (o escribe 'fin' para terminar): ")

    if nombre.lower() == "fin":
        break

    nombres.append(nombre)

print("Nombres introducidos:")
for nombre in nombres:
    print(nombre)
