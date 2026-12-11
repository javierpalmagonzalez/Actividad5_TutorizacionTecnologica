datos = input("Introduce tu nombre, profesión y edad, separados por comas: ")

nombre, profesion, edad = datos.split(",")

print(f"Tu edad es: {edad.strip()}")
