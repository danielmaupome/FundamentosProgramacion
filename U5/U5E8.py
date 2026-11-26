# Python permite recibir una cantidad variable de argumentos mediante *args.
# Haremos una función promediar, que recibirá una cantidad de valores distinta.

def promediar(*calificaciones):
    suma = 0

    for calificacion in calificaciones:
        suma += calificacion

    promedio = suma / len(calificaciones)

    return promedio


print("Promedio 1:", promediar(80, 90))
print("Promedio 2:", promediar(85, 90, 75))
print("Promedio 3:", promediar(100, 90, 85, 95, 80))