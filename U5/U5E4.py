# En este programa, voy a importar las funciones de
# conversión de unidades que definí en el archivo U5E4.py.
import U5E3 as U5E3

# Ahora, voy a utilizar las funciones importadas para realizar
# algunas conversiones de unidades. Por ejemplo, voy a convertir
# pulgadas a centímetros, pies a metros y grados Fahrenheit a Celsius
pulgadas = float(input("Ingrese la cantidad de pulgadas: "))
centimetros = U5E3.pulgadas_a_centimetros(pulgadas)
print(f"{pulgadas} pulgadas son {centimetros:.2f} centímetros.")

pies = float(input("Ingrese la cantidad de pies: "))
metros = U5E3.pies_a_metros(pies)
print(f"{pies} pies son {metros:.2f} metros.")

fahrenheit = float(input("Ingrese la cantidad de grados Fahrenheit: "))
celsius = U5E3.fahrenheit_a_celsius(fahrenheit)
print(f"{fahrenheit} grados Fahrenheit son {celsius:^5.2f}ºC.")