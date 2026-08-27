"""
Funciones del sistema de gestión de parqueadero.

Estructura de datos principal:
    vehiculos: list[dict]
        Cada elemento representa un vehículo con las claves:
            - placa (str)
            - tipo (str): "moto", "carro" o "camioneta"
            - categoria (str): "normal", "personal" o "proveedor"
            - hora_entrada (float): hora de ingreso (ej: 8.5 = 8:30 a.m.)
            - hora_salida (float | None): hora de salida, None mientras esté activo
            - valor_pagado (int): tarifa cobrada al salir, 0 mientras esté activo
            - activo (bool): True si el vehículo sigue en el parqueadero
"""

CAPACIDAD_MAXIMA = 10
TOTAL_INGRESOS_PERMITIDOS = 15

TARIFAS_POR_HORA = {
    "moto": 2000,
    "carro": 3500,
    "camioneta": 5000,
}

DESCUENTOS_POR_CATEGORIA = {
    "personal": 1.0,   # 100% de descuento
    "proveedor": 0.2,  # 20% de descuento
    "normal": 0.0,     # sin descuento
}


def registrar_ingreso(vehiculos):
    """
    Registra vehículos uno a uno hasta completar 15 ingresos o hasta
    que el usuario decida terminar. No permite repetir una placa activa.

    Parámetros:
        vehiculos (list[dict]): lista de vehículos registrados hasta el momento.

    Retorna:
        list[dict]: la lista de vehículos actualizada.
    """
    ingresos_realizados = 0

    while ingresos_realizados < TOTAL_INGRESOS_PERMITIDOS:
        if not validar_cupo(vehiculos, CAPACIDAD_MAXIMA):
            print("No hay cupo disponible en este momento.")
            break

        continuar = input("¿Desea registrar un ingreso? (s/n): ").strip().lower()
        if continuar != "s":
            break

        placa_ingresada = input("Placa del vehículo: ").strip().upper()

        if placa_ya_activa(vehiculos, placa_ingresada):
            print(f"La placa {placa_ingresada} ya se encuentra activa. No se puede repetir.")
            continue

        tipo_vehiculo = input("Tipo (moto/carro/camioneta): ").strip().lower()
        if tipo_vehiculo not in TARIFAS_POR_HORA:
            print("Tipo de vehículo inválido.")
            continue

        categoria_vehiculo = input("Categoría (normal/personal/proveedor): ").strip().lower()
        if categoria_vehiculo not in DESCUENTOS_POR_CATEGORIA:
            print("Categoría inválida.")
            continue

        hora_entrada = leer_hora("Hora de entrada (formato 24h, ej: 8.5): ")
        if hora_entrada is None:
            continue

        nuevo_vehiculo = {
            "placa": placa_ingresada,
            "tipo": tipo_vehiculo,
            "categoria": categoria_vehiculo,
            "hora_entrada": hora_entrada,
            "hora_salida": None,
            "valor_pagado": 0,
            "activo": True,
        }

        vehiculos.append(nuevo_vehiculo)
        ingresos_realizados += 1
        print(f"Vehículo {placa_ingresada} registrado correctamente.\n")

    return vehiculos


def validar_cupo(vehiculos, capacidad):
    """
    Cuenta cuántos vehículos tienen activo=True y determina si aún
    existe espacio disponible.

    Parámetros:
        vehiculos (list[dict]): lista de vehículos registrados.
        capacidad (int): capacidad máxima simultánea del parqueadero.

    Retorna:
        bool: True si existe cupo, False en caso contrario.
    """
    vehiculos_activos = contar_vehiculos_activos(vehiculos)
    return vehiculos_activos < capacidad


def calcular_horas(hora_entrada, hora_salida):
    """
    Calcula las horas de permanencia de un vehículo. Si la diferencia
    es menor que 1, se cobra 1 hora completa.

    Parámetros:
        hora_entrada (float): hora en que ingresó el vehículo.
        hora_salida (float): hora en que sale el vehículo.

    Retorna:
        float: cantidad de horas a cobrar, o -1 si los datos son inválidos.
    """
    if hora_entrada is None or hora_salida is None:
        return -1

    if hora_salida <= hora_entrada:
        return -1

    horas_permanencia = hora_salida - hora_entrada

    if horas_permanencia < 1:
        horas_permanencia = 1

    return horas_permanencia


def calcular_tarifa(tipo, categoria, horas):
    """
    Aplica la tarifa por hora según el tipo de vehículo y el
    descuento correspondiente a la categoría.

    Parámetros:
        tipo (str): "moto", "carro" o "camioneta".
        categoria (str): "normal", "personal" o "proveedor".
        horas (float): cantidad de horas de permanencia.

    Retorna:
        float: valor final a pagar. 0 si los datos son inválidos.
    """
    if tipo not in TARIFAS_POR_HORA or categoria not in DESCUENTOS_POR_CATEGORIA or horas <= 0:
        return 0

    tarifa_base = TARIFAS_POR_HORA[tipo] * horas
    porcentaje_descuento = DESCUENTOS_POR_CATEGORIA[categoria]
    valor_final = tarifa_base * (1 - porcentaje_descuento)

    return valor_final


def registrar_salida(vehiculos, placa):
    """
    Busca la placa activa, solicita la hora de salida, calcula la
    permanencia y la tarifa, y actualiza el registro del vehículo.

    Parámetros:
        vehiculos (list[dict]): lista de vehículos registrados.
        placa (str): placa del vehículo que va a salir.

    Retorna:
        bool: True si la salida fue registrada correctamente,
              False si la placa no existe o los datos son inválidos.
    """
    vehiculo_encontrado = None

    for vehiculo in vehiculos:
        if vehiculo["placa"] == placa and vehiculo["activo"]:
            vehiculo_encontrado = vehiculo
            break

    if vehiculo_encontrado is None:
        print(f"No se encontró un vehículo activo con placa {placa}.")
        return False

    hora_salida = leer_hora("Hora de salida (formato 24h, ej: 10.5): ")

    horas_permanencia = calcular_horas(vehiculo_encontrado["hora_entrada"], hora_salida)
    if horas_permanencia == -1:
        print("Datos de salida inválidos. No se registró la salida.")
        return False

    valor_a_pagar = calcular_tarifa(
        vehiculo_encontrado["tipo"],
        vehiculo_encontrado["categoria"],
        horas_permanencia,
    )

    vehiculo_encontrado["hora_salida"] = hora_salida
    vehiculo_encontrado["valor_pagado"] = valor_a_pagar
    vehiculo_encontrado["activo"] = False

    print(f"Salida registrada. Total a pagar: ${valor_a_pagar:,.0f}")
    return True


def generar_cierre(vehiculos):
    """
    Muestra un resumen del turno: total de vehículos registrados,
    vehículos aún activos, ingresos recaudados, promedio de horas
    de los vehículos que ya salieron y el tipo de vehículo más frecuente.

    Parámetros:
        vehiculos (list[dict]): lista de vehículos registrados.

    Retorna:
        None
    """
    total_vehiculos = len(vehiculos)
    vehiculos_activos = contar_vehiculos_activos(vehiculos)
    ingresos_recaudados = 0
    suma_horas_salidas = 0
    cantidad_salidas = 0
    contador_por_tipo = {}

    for vehiculo in vehiculos:
        ingresos_recaudados += vehiculo["valor_pagado"]

        if not vehiculo["activo"] and vehiculo["hora_salida"] is not None:
            horas_vehiculo = calcular_horas(vehiculo["hora_entrada"], vehiculo["hora_salida"])
            if horas_vehiculo != -1:
                suma_horas_salidas += horas_vehiculo
                cantidad_salidas += 1

        tipo_vehiculo = vehiculo["tipo"]
        if tipo_vehiculo in contador_por_tipo:
            contador_por_tipo[tipo_vehiculo] += 1
        else:
            contador_por_tipo[tipo_vehiculo] = 1

    if cantidad_salidas > 0:
        promedio_horas = suma_horas_salidas / cantidad_salidas
    else:
        promedio_horas = 0

    tipo_mas_frecuente = None
    mayor_cantidad = 0
    for tipo_vehiculo, cantidad in contador_por_tipo.items():
        if cantidad > mayor_cantidad:
            mayor_cantidad = cantidad
            tipo_mas_frecuente = tipo_vehiculo

    print("\n----- CIERRE DE TURNO -----")
    print(f"Total de vehículos registrados: {total_vehiculos}")
    print(f"Vehículos aún activos: {vehiculos_activos}")
    print(f"Ingresos recaudados: ${ingresos_recaudados:,.0f}")
    print(f"Promedio de horas (vehículos que salieron): {promedio_horas:.2f}")
    if tipo_mas_frecuente:
        print(f"Tipo de vehículo más frecuente: {tipo_mas_frecuente} ({mayor_cantidad} ingresos)")
    else:
        print("Tipo de vehículo más frecuente: sin datos")
    print("----------------------------\n")


# ---------- Funciones auxiliares ----------

def contar_vehiculos_activos(vehiculos):
    """Cuenta cuántos vehículos de la lista tienen activo=True."""
    total_activos = 0
    for vehiculo in vehiculos:
        if vehiculo["activo"]:
            total_activos += 1
    return total_activos


def placa_ya_activa(vehiculos, placa):
    """Verifica si una placa ya está registrada como activa."""
    for vehiculo in vehiculos:
        if vehiculo["placa"] == placa and vehiculo["activo"]:
            return True
    return False


def leer_hora(mensaje):
    """Pide una hora por teclado y valida que sea numérica."""
    entrada_usuario = input(mensaje).strip()
    try:
        return float(entrada_usuario)
    except ValueError:
        print("Hora inválida, debe ser un número.")
        return None
