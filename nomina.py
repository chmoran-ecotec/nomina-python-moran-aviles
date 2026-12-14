# -*- coding: utf-8 -*-
"""
Sistema de nómina en Python
Asignatura: Programación I - Unidad 2
Calcula el rol de pagos mensual de un empleado, valida la cédula
ecuatoriana y muestra un recibo con el sueldo neto a pagar.
"""

# ----------------------------------------------------------------------
# CONSTANTES (valores fijos que pide la actividad)
# ----------------------------------------------------------------------
HORAS_MES = 240            # horas laborales al mes para calcular el valor de la hora
RECARGO_HORA_EXTRA = 1.5   # recargo del 50 %
PORCENTAJE_IESS = 0.0945   # aporte personal al IESS: 9,45 %
MAX_HORAS_EXTRA = 60       # límite de horas extra por mes


# ----------------------------------------------------------------------
# FUNCIONES PARA LEER DATOS SIN QUE EL PROGRAMA SE CIERRE
# ----------------------------------------------------------------------
def pedir_decimal(mensaje):
    """Pide un número decimal. Si el usuario escribe letras, avisa y vuelve a preguntar."""
    while True:
        try:
            return float(input(mensaje).replace(",", "."))
        except ValueError:
            print("  ERROR: debe escribir un número (ejemplo: 450.50). Intente de nuevo.")


def pedir_entero(mensaje):
    """Pide un número entero. Si el usuario escribe letras o decimales, avisa y vuelve a preguntar."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("  ERROR: debe escribir un número entero (ejemplo: 10). Intente de nuevo.")


def pedir_texto(mensaje):
    """Pide un texto que no puede estar vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto == "":
            print("ERROR: este dato no puede quedar vacío. Intente de nuevo.")
        elif texto.replace(" ", "").isalpha():
            return texto
        else:
            print("ADVERTENCIA : El texto solo debe contener letras. Intente nuevamente.")


# ----------------------------------------------------------------------
# VALIDACIÓN DE LA CÉDULA ECUATORIANA (dígito verificador)
# ----------------------------------------------------------------------
def validar_cedula(cedula):
    """Devuelve (True, "") si la cédula es válida; si no, (False, motivo)."""

    # Regla 1: exactamente 10 caracteres y todos números
    if len(cedula) != 10 or not cedula.isdigit():
        return False, "La cédula debe tener exactamente 10 dígitos numéricos."

    # Regla 2: provincia entre 01 y 24, o 30 (ecuatorianos en el exterior)
    provincia = int(cedula[0:2])
    if not ((1 <= provincia <= 24) or provincia == 30):
        return False, "Los dos primeros dígitos (provincia) deben estar entre 01 y 24, o ser 30."

    # Regla 3: el tercer dígito debe ser menor que 6
    if int(cedula[2]) >= 6:
        return False, "El tercer dígito debe ser menor que 6."

    # Reglas 4 y 5: multiplicar por 2,1,2,1,2,1,2,1,2 y sumar
    coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
    suma = 0
    for posicion in range(9):
        producto = int(cedula[posicion]) * coeficientes[posicion]
        if producto > 9:
            producto = producto - 9
        suma = suma + producto

    # Regla 6: calcular el dígito verificador a partir del residuo
    residuo = suma % 10
    if residuo == 0:
        digito_verificador = 0
    else:
        digito_verificador = 10 - residuo

    # Regla 7: comparar con el décimo dígito
    if digito_verificador != int(cedula[9]):
        return False, "El dígito verificador no coincide: la cédula no es válida."

    return True, ""


# ----------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ----------------------------------------------------------------------
def main():
    print("=" * 50)
    print("        SISTEMA DE NÓMINA - ROL DE PAGOS")
    print("=" * 50)

    # ---- 4.1 Ingreso de datos ----
    nombre = pedir_texto("Nombre del empleado: ")
    cedula = input("Número de cédula: ").strip()

    # ---- 4.2 Validar la cédula antes de seguir ----
    es_valida, motivo = validar_cedula(cedula)
    if not es_valida:
        print(f"\nCédula inválida. {motivo}")
        print("No se puede continuar con el cálculo de la nómina.")
        return  # termina el programa sin calcular

    print("  Cédula válida.")
    cargo = pedir_texto("Cargo: ")

    # Sueldo base: debe ser mayor que 0
    while True:
        sueldo_base = pedir_decimal("Sueldo base mensual (USD): ")
        if sueldo_base > 0:
            break
        print("  ERROR: el sueldo base debe ser mayor que 0.")

    # Horas extra: entre 0 y 60
    while True:
        horas_extra = pedir_entero("Horas extra trabajadas en el mes: ")
        if 0 <= horas_extra <= MAX_HORAS_EXTRA:
            break
        print(f"  ERROR: las horas extra deben estar entre 0 y {MAX_HORAS_EXTRA}.")

    # Bono: no puede ser negativo
    while True:
        bono = pedir_decimal("Bono adicional (USD, puede ser 0): ")
        if bono >= 0:
            break
        print("  ERROR: el bono no puede ser negativo.")

    # ---- 4.3 Cálculo de ingresos ----
    valor_hora = sueldo_base / HORAS_MES
    pago_horas_extra = horas_extra * valor_hora * RECARGO_HORA_EXTRA
    total_ingresos = sueldo_base + pago_horas_extra + bono

    # Anticipos: no negativos y no mayores que el total de ingresos
    # (se pide después de calcular los ingresos para poder compararlos)
    while True:
        anticipos = pedir_decimal("Anticipos o préstamos a descontar (USD): ")
        if anticipos < 0:
            print("  ERROR: los anticipos no pueden ser negativos.")
        elif anticipos > total_ingresos:
            print(f"  ERROR: los anticipos no pueden superar el total de ingresos "
                  f"($ {total_ingresos:.2f}).")
        else:
            break

    # ---- 4.3 Cálculo de descuentos y sueldo neto ----
    aporte_iess = total_ingresos * PORCENTAJE_IESS
    total_descuentos = aporte_iess + anticipos
    sueldo_neto = total_ingresos - total_descuentos

    # ---- 4.4 Clasificación por rango según el sueldo neto ----
    if sueldo_neto < 500:
        rango = "Rango bajo"
    elif sueldo_neto <= 1000:
        rango = "Rango medio"
    else:
        rango = "Rango alto"

    # ---- 4.5 Salida: recibo ordenado ----
    print()
    print("=" * 50)
    print("              RECIBO DE PAGO MENSUAL")
    print("=" * 50)
    print(f"Empleado : {nombre}")
    print(f"Cédula   : {cedula}")
    print(f"Cargo    : {cargo}")
    print("-" * 50)
    print("INGRESOS")
    print(f"  Sueldo base ............ $ {sueldo_base:>10.2f}")
    print(f"  Horas extra ({horas_extra:>2} h) ..... $ {pago_horas_extra:>10.2f}")
    print(f"  Bono adicional ......... $ {bono:>10.2f}")
    print(f"  TOTAL INGRESOS ......... $ {total_ingresos:>10.2f}")
    print("-" * 50)
    print("DESCUENTOS")
    print(f"  Aporte IESS (9,45 %) ... $ {aporte_iess:>10.2f}")
    print(f"  Anticipos/préstamos .... $ {anticipos:>10.2f}")
    print(f"  TOTAL DESCUENTOS ....... $ {total_descuentos:>10.2f}")
    print("=" * 50)
    print(f"Sueldo neto: $ {sueldo_neto:.2f}")
    print(f"Clasificación: {rango}")
    print("=" * 50)


if __name__ == "__main__":
    main()
    # Evita que la ventana del ejecutable se cierre sola
    input("\nPresione Enter para salir...")
