def calcular_descuento(precio_original, porcentaje):
    descuento = precio_original * (porcentaje / 100)
    return precio_original - descuento

precio = float(input("Ingrese el precio original: "))
porcentaje = float(input("Ingrese el porcentaje de descuento: "))

precio_final = calcular_descuento(precio, porcentaje)
print("El precio con descuento es:", precio_final)
