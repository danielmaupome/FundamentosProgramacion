# Es muy importante que el método de la función sea declarado 
# antes de que se llame a la función. Si intentamos llamar a 
# una función antes de su definición, Python generará un error 
# indicando que la función no está definida. Por ejemplo, si 
# intentamos ejecutar el siguiente código:
# res=potencia(2, 3)
# print(f"El resultado de la potencia es: {res}")
# def potencia(base, exponente):
#     return base ** exponente
# Me va a saltar un error ya que Python ejecuta el código
# de arriba hacia abajo.

# Los parámetros de una función son variables que se definen 
# dentro de los paréntesis de la declaración de la función. 
# Estos parámetros permiten que la función reciba valores 
# externos cuando se llama. Por ejemplo, en la función 
# `potencia(base, exponente)`, `base` y `exponente` son 
# parámetros que representan los valores que se utilizarán 
# para calcular la potencia.
def potencia(base, exponente):
    return base ** exponente
a = int(input("Ingrese el exponente: "))
b = int(input("Ingrese la base: "))
# Verificamos el paso de parámetros, ya que en la función potencia, 
# el primer parámetro es la base y el segundo es el exponente. Por 
# lo tanto, debemos pasar los argumentos en el orden correcto.
# En este caso, mandamos primero el exponente y luego la base, 
# ya que queremos calcular b elevado a la a.

# Estamos enviando primero a, que es exponente, y luego b, que es la base. 
# Esto es importante porque la función `potencia` espera que el primer 
# argumento sea la base y el segundo sea el exponente.
# Esto quiere decir que el paso de parámetros es por posición, ya que el 
# primer argumento se asigna al primer parámetro y el segundo argumento 
# se asigna al segundo parámetro. En mi ejemplo, el resultado será incorrecto,
#  ya que estoy pasando los parámetros en el orden incorrecto.
res = potencia(a, b)
print(f"El resultado de {b} elevado a la {a} es: {res}")

# Podemos evitar esto aclarando los parámetros al momento de llamar a la función,
# de esta manera, no importa el orden en que pasemos los argumentos.

res = potencia(exponente=a, base=b)
print(f"El resultado de {b} elevado a la {a} es: {res}")