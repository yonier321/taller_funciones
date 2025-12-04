def calcular_nomina(valor_hora, horas_trabajadas, fondo_empleados, otras_deducciones, activo):
    if activo:
        salario_bruto = valor_hora * horas_trabajadas
        total_deducciones = fondo_empleados + otras_deducciones
        total_pagar = salario_bruto - total_deducciones
        return total_pagar
    else:
        return 0

valor_hora = float(input("Ingrese el valor por hora: "))
horas = float(input("Ingrese las horas trabajadas: "))
fondo = float(input("Ingrese deducción de fondo de empleados: "))
otras = float(input("Ingrese otras deducciones: "))
activo = input("¿El empleado está activo? (si/no): ").lower() == "si"

total_nomina = calcular_nomina(valor_hora, horas, fondo, otras, activo)
print("El total a pagar de la nómina es:", total_nomina)
