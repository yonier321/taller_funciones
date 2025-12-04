def total_pasajes(d1, d2, d3, d4, d5, d6):
    return d1 + d2 + d3 + d4 + d5 + d6

g1 = float(input("Gasto día 1: "))
g2 = float(input("Gasto día 2: "))
g3 = float(input("Gasto día 3: "))
g4 = float(input("Gasto día 4: "))
g5 = float(input("Gasto día 5: "))
g6 = float(input("Gasto día 6: "))

total = total_pasajes(g1, g2, g3, g4, g5, g6)
print("El total gastado en pasajes es:", total)
