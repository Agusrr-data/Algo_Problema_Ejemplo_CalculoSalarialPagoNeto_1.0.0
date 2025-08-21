"""
CÁLCULO DEL PAGO NETO DE UN TRABAJADOR
Descripción:
    Este programa calcula el pago neto de un trabajador, a partir del número
    de horas trabajadas, la tarifa por hora y la tasa de impuestos correspondiente.
Autor: Agusrr-data
Versión: 1.0.0
"""

# Mensaje de bienvenida
print("Bienvenido al sistema de cálculo de Pago Neto de un trabajador.")
print("Por favor, ingrese los datos solicitados.\n")

# Entrada de datos
nombre_trabajador = input("Ingrese el nombre completo del trabajador: ")

try:
    horas_trabajadas = float(input("Ingrese las horas trabajadas en la semana: "))
    tarifa_hora = float(input("Ingrese la tarifa por hora (MXN): "))
    tasa_impuestos = float(input("Ingrese la tasa de impuestos (ej. 0.16 para 16%): "))
    
    # Validaciones básicas
    if horas_trabajadas <= 0 or tarifa_hora <= 0 or not (0 <= tasa_impuestos <= 1):
        print("\nError: Entrada inválida. Verifique que los valores sean positivos y la tasa de impuestos esté entre 0 y 1.")
    else:
        # Cálculos
        ingreso_bruto = horas_trabajadas * tarifa_hora
        impuestos = ingreso_bruto * tasa_impuestos
        pago_neto = ingreso_bruto - impuestos

        # Resultados
        print("\nResumen del cálculo:")
        print(f"Trabajador: {nombre_trabajador}")
        print(f"Ingreso bruto: {ingreso_bruto:,.2f} MXN")
        print(f"Impuestos aplicados: {impuestos:,.2f} MXN")
        print(f"Pago neto: {pago_neto:,.2f} MXN")

except ValueError:
    print("\nError: Entrada no válida. Asegúrese de ingresar solo números para horas, tarifa e impuestos.")

# Cierre
print("\nGracias por utilizar el sistema. ¡Vuelva pronto!")

