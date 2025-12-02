valorCompra = int(input("Ingrese el valor de la compra: "))
total = 0

if valorCompra > 100000:
    descuento = valorCompra * 0.1
    total = valorCompra - descuento
    print(f"Tiene descuento de {descuento:,.2f} y el total de la compra es  {total:,.2f}")
else:
    print(f"No tiene descuento, el total de la compra es: {valorCompra}")