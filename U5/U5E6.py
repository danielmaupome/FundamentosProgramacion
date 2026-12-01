# Algo parecido a la sobrecarga de métodos la encontramos cuando
# declaramos métodos con valores predeterminados. Supongamos que
# nos encontramos trabajando en una tienda exclusiva, que nos 
# permite otorgarle algún descuento a ciertos clientes.
# crearemos un método llamado total_a_pagar, que recibirá dos atributos
# uno es la cantidad y otro un descuento, el cual empezará con un valor de 1

def total_a_pagar(cantidad, descto = 0):
    return cantidad*(1-descto)

cant_cte1 = float(input("Cantidad a pagar?: $"))
des = input("Se otorga descuento [s/n]")
if des == "s" or des == "si":
    porc = float(input("Dame el porcentaje de descuento: "))
    cliente1 = total_a_pagar(cant_cte1, porc/100)
else:
    cliente1 = total_a_pagar(cant_cte1)
print(f"El Cliente 1 pagará: ${cliente1:.2f}")

