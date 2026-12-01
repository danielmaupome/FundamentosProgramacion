# Ahora, vamos a crear un archivo donde guardaremos
# distintas conversiones de unidades entre el Sistema Inglés
# y el Sistema Internacional. Para ello, definiremos varias
# funciones que realizarán estas conversiones. 

def pulgadas_a_centimetros(pulgadas):
    return pulgadas * 2.54

def centimetros_a_pulgadas(centimetros):
    return centimetros / 2.54

def pies_a_metros(pies):
    return pies * 0.3048

def metros_a_pies(metros):
    return metros / 0.3048

def yardas_a_metros(yardas):
    return yardas * 0.9144

def metros_a_yardas(metros):
    return metros / 0.9144

def libras_a_kilogramos(libras):
    return libras * 0.453592

def kilogramos_a_libras(kilogramos):
    return kilogramos / 0.453592

def fahrenheit_a_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def celsius_a_fahrenheit(celsius):
    return (celsius * 9/5) + 32