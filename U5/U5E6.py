# En el caso del ejemplo, el código tiene un nombre corto,
# pero, ¿qué pasa cuando el nombre es más largo?
# Supongamos que nuestro código se llamara Conversiones_SI_a_SMD.py
# y que quisiéramos importar este código en otro archivo.
# Definitivamente nos conviene usar los alias para acortar el nombre 
# del código que estamos importando.

import U5E4 as c # Llamaremos c al archivo U5E4
libras = float(input("Ingresa cuantas libras convertiremos -->"))
# En lugar de usar U5E4.metodo, usamos c.metodo 
k = c.libras_a_kilogramos(libras)
print(f"{libras}lb equivalen a {k:.2f}kg")