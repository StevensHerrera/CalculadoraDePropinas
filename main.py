# input
# print
# (suma,resta,division,multiplicacion)
# (if-elif-else)
nombreusuario = input("Ingrese su usuario: ")

try:
    preciocomida = float(input("Ingrese el precio de su comida: "))

    if preciocomida < 20:
        propina=preciocomida*0.10
        print("Valor de la propina: $",propina)
        print("El total de su factura es: $", preciocomida+propina)
    elif preciocomida >= 20 <= 50:
        propina=preciocomida*0.15
        print("Valor de la propina: $",propina)
        print("El total de su factura es: $", preciocomida+propina)
    elif preciocomida > 50:
        propina=preciocomida*0.20
        print("Valor de la propina: $",propina)
        print("El total de su factura es: $", preciocomida+propina)

except ValueError:
    print("ERROR: Ingrese un número valido para el precio")
