# detectores.py

from bd import obtener_ultimos_datos


def temperatura_en_descenso(
    conn,
    id_estacion,
    n=4,
    delta_min=0.5,
    tolerancia=0.2
):
    """
    Detecta si la temperatura presenta una tendencia descendente.

    Criterio:
    1) El descenso total entre la muestra más antigua y la más reciente
       debe ser mayor o igual a delta_min.
    2) La mayoría de las transiciones deben ser descendentes,
       permitiendo una pequeña tolerancia para ruido.
    """

    datos = obtener_ultimos_datos(conn, id_estacion, n)

    if len(datos) < n:
        return False

    # datos vienen ordenados del más nuevo al más viejo
    temperaturas = [
        d["temperatura"] for d in datos
        if d["temperatura"] is not None
    ]

    if len(temperaturas) < n:
        return False

    # Muestra más antigua y más reciente
    temp_reciente = temperaturas[0]
    temp_antigua = temperaturas[-1]

    # 1) Descenso total
    if (temp_antigua - temp_reciente) < delta_min:
        return False

    # 2) Tendencia mayoritariamente descendente
    transiciones_validas = 0
    for i in range(len(temperaturas) - 1):
        if temperaturas[i+1] <= temperaturas[i] + tolerancia:
            transiciones_validas += 1

    return transiciones_validas >= len(temperaturas) - 2


def temperatura_en_ascenso(
    conn,
    id_estacion,
    n=4,
    delta_min=0.5,
    tolerancia=0.2
):
    """
    Detecta si la temperatura presenta una tendencia ascendente.

    Criterio simétrico a temperatura_en_descenso:
    1) El aumento total debe ser mayor o igual a delta_min.
    2) La mayoría de las transiciones deben ser ascendentes,
       permitiendo una pequeña tolerancia para ruido.
    """

    datos = obtener_ultimos_datos(conn, id_estacion, n)

    if len(datos) < n:
        return False

    temperaturas = [
        d["temperatura"] for d in datos
        if d["temperatura"] is not None
    ]

    if len(temperaturas) < n:
        return False

    temp_reciente = temperaturas[0]
    temp_antigua = temperaturas[-1]

    # 1) Ascenso total
    if (temp_reciente - temp_antigua) < delta_min:
        return False

    # 2) Tendencia mayoritariamente ascendente
    transiciones_validas = 0
    for i in range(len(temperaturas) - 1):
        if temperaturas[i+1] >= temperaturas[i] - tolerancia:
            transiciones_validas += 1

    return transiciones_validas >= len(temperaturas) - 2
