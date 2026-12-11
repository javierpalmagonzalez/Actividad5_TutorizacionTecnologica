while True:
    try:
        nota = float(input("Introduce la nota de la asignatura (de 0 a 10): "))

        if 0 <= nota <= 10:
            break

        print("La nota debe estar comprendida entre 0 y 10.")
    except ValueError:
        print("Introduce una nota numérica válida.")

if nota < 5:
    calificacion = "SUSPENSO"
elif nota < 6:
    calificacion = "APROBADO"
elif nota < 7:
    calificacion = "BIEN"
elif nota < 9:
    calificacion = "NOTABLE"
else:
    calificacion = "SOBRESALIENTE"

print(f"Calificación: {calificacion}")
