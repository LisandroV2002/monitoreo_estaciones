# bd.py
import psycopg
import os
from dotenv import load_dotenv
from psycopg.rows import dict_row

# Cargar variables del .env
load_dotenv()

def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        row_factory=dict_row
    )

# -----------------------------------------------------
# Obtener últimos N datos de una estación
# -----------------------------------------------------
def obtener_ultimos_datos(conn, id_estacion, cantidad):
    """
    Devuelve una lista de los últimos <cantidad> registros de datos_rem_temp
    ordenados del más nuevo al más viejo.
    """
    with conn.cursor() as cur:
        cur.execute("""
            SELECT fecha_hora, temperatura, humedad, precipitacion,
                   viento_velocidad, viento_direccion
            FROM datos_rem_temp
            WHERE id_estacion = %s
            ORDER BY fecha_hora DESC
            LIMIT %s;
        """, (id_estacion, cantidad))

        rows = cur.fetchall()

    # Si no hay datos
    if not rows:
        return []

    # Convertir a floats donde corresponde
    for r in rows:
        if r["temperatura"] is not None:
            r["temperatura"] = float(r["temperatura"])
        if r["humedad"] is not None:
            r["humedad"] = float(r["humedad"])
        if r["precipitacion"] is not None:
            r["precipitacion"] = float(r["precipitacion"])
        if r["viento_velocidad"] is not None:
            r["viento_velocidad"] = float(r["viento_velocidad"])

    return rows


# -----------------------------------------------------
# Obtener el último registro (solo uno)
# -----------------------------------------------------
def obtener_ultimo_registro(conn, id_estacion):
    """
    Devuelve el registro más reciente de la estación o None.
    """
    with conn.cursor() as cur:
        cur.execute("""
            SELECT fecha_hora, temperatura, humedad, precipitacion,
                   viento_velocidad, viento_direccion
            FROM datos_rem_temp
            WHERE id_estacion = %s
            ORDER BY fecha_hora DESC
            LIMIT 1;
        """, (id_estacion,))

        row = cur.fetchone()

    if not row:
        return None

    # Convertir campos a float
    for key in ["temperatura", "humedad", "precipitacion", "viento_velocidad"]:
        if row[key] is not None:
            row[key] = float(row[key])

    return row