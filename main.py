# input
# print
# (suma,resta,division,multiplicacion)
# (if-elif-else)
nombreusuario = input("Ingrese su usuario: ")

try:
    preciocomida = float(input("Ingrese el precio de su comida: "))

    if preciocomida < 20:
        print("El total de su factura es: $", preciocomida+(preciocomida*0.10))
    elif preciocomida >= 20 <= 50:
        print("El total de su factura es: $", preciocomida+(preciocomida*0.15))
    elif preciocomida > 50:
        print("El total de su factura es: $", preciocomida+(preciocomida*0.20))

except ValueError:
    print("ERROR: Ingrese un número valido para el precio")
