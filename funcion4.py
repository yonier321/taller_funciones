def calcular_ganancia(costo_unitario, precio_venta):
    return precio_venta - costo_unitario

costo = float(input("Ingrese el costo unitario: "))
precio = float(input("Ingrese el precio de venta: "))

ganancia = calcular_ganancia(costo, precio)
print("La ganancia obtenida es:", ganancia)
