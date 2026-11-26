# En Python, una función es un bloque de código reutilizable
# que realiza una tarea específica. Se define utilizando la 
# palabra clave `def`, seguida del nombre de la función y 
# paréntesis que pueden contener parámetros. A continuación, 
# se muestra un ejemplo de cómo definir y utilizar una función 
# para sumar dos números:
def suma(a, b):
    return a + b

operando_a = int(input("Ingrese el primer operando: "))
operando_b = int(input("Ingrese el segundo operando: "))
res = suma(operando_a, operando_b)
print(f"La suma de {operando_a} y {operando_b} es: {res}")

