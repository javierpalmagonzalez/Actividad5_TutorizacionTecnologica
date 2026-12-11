import math

radio = float(input("Introduce el radio de la esfera: "))

area = 4 * math.pi * radio ** 2
volumen = (4 / 3) * math.pi * radio ** 3

print(f"El área de la esfera es: {area:.2f}")
print(f"El volumen de la esfera es: {volumen:.2f}")
