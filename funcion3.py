def total_venta(precio_unitario, cantidad):
    return precio_unitario * cantidad

precio = float(input("Ingrese el precio unitario: "))
cantidad = int(input("Ingrese la cantidad vendida: "))

total = total_venta(precio, cantidad)
print("El total de la venta es:", total)
