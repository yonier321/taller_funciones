def saldo_final_inventario(saldo_inicial, cantidad_comprada, cantidad_vendida, cantidad_baja):
    saldo = saldo_inicial + cantidad_comprada - cantidad_vendida - cantidad_baja
    return saldo

saldo_inicial = int(input("Ingrese el saldo inicial: "))
cantidad_comprada = int(input("Ingrese las cantidades compradas: "))
cantidad_vendida = int(input("Ingrese las cantidades vendidas: "))
cantidad_baja = int(input("Ingrese las cantidades dadas de baja: "))

saldo_final = saldo_final_inventario(
    saldo_inicial,
    cantidad_comprada,
    cantidad_vendida,
    cantidad_baja
)

print("El saldo final del inventario es:", saldo_final)
