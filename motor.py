# motor.py

import time
from datetime import datetime, timedelta
from notificador import enviar_mensaje

from bd import get_connection
from detectores import (
    temperatura_en_descenso,
    temperatura_en_ascenso
)
from rutas import RUTAS


class Motor:
    def __init__(self, intervalo_segundos=600):
        """
        intervalo_segundos: cada cuánto se ejecuta el monitoreo (default 10 min)
        """
        self.intervalo = intervalo_segundos

        # Estado interno por ruta
        # nombre_ruta -> { idx, t0 }
        self.estado_rutas = {
            ruta["nombre"]: {
                "idx": 0,
                "t0": None
            }
            for ruta in RUTAS
        }

        # Conexión persistente a la BD
        self.conn = get_connection()

    # -------------------------------------------------

    def step(self):
        """
        Ejecuta un ciclo de monitoreo para todas las rutas.
        """
        for ruta in RUTAS:
            self._procesar_ruta(ruta)

    # -------------------------------------------------

    def _procesar_ruta(self, ruta):
        nombre = ruta["nombre"]
        tipo = ruta["tipo"]
        estaciones = ruta["estaciones"]
        distancias = ruta["distancias_km"]
        velocidad = ruta["velocidad_kmh"]
        ventana = ruta["ventana_min"]
        alertas = ruta.get("alertas", {})

        estado = self.estado_rutas[nombre]
        idx = estado["idx"]
        t0 = estado["t0"]

        id_estacion = estaciones[idx]

        # -------------------------------------------------
        # Caso 1: primera estación (origen)
        # -------------------------------------------------
        if idx == 0:
            hay_tendencia = self._evaluar_estacion(
                tipo, id_estacion
            )

            if hay_tendencia:
                print(f"[{nombre}] Inicio de evento en estación {id_estacion}")

                enviar_mensaje(f"[{nombre}] Inicio de evento en estación {id_estacion}")
                
                estado["idx"] = 1
                estado["t0"] = datetime.now()
            return

        # -------------------------------------------------
        # Caso 2: estaciones intermedias (con ventana)
        # -------------------------------------------------
        distancia = distancias[idx]

        # Tiempo estimado de llegada (minutos)
        tiempo_estimado = (distancia / velocidad) * 60

        ahora = datetime.now()
        minutos_transcurridos = (ahora - t0).total_seconds() / 60

        # Demasiado pronto → no evaluar
        if minutos_transcurridos < (tiempo_estimado - ventana):
            return

        # Demasiado tarde → evento perdido
        if minutos_transcurridos > (tiempo_estimado + ventana):
            print(f"[{nombre}] Ventana superada en estación {id_estacion}, reiniciando ruta")

            enviar_mensaje(f"[{nombre}] Ventana superada en estación {id_estacion}, reiniciando ruta")
            
            estado["idx"] = 0
            estado["t0"] = None
            return

        # Dentro de la ventana → evaluar estación
        hay_tendencia = self._evaluar_estacion(
            tipo, id_estacion
        )

        if hay_tendencia:
            print(f"[{nombre}] Tendencia confirmada en estación {id_estacion}")

            enviar_mensaje(f"[{nombre}] Tendencia confirmada en estación {id_estacion}")

            if id_estacion in alertas:
                enviar_mensaje(f"⚠️ ALERTA: {alertas[id_estacion]}")

            estado["idx"] += 1
            estado["t0"] = ahora

            if estado["idx"] >= len(estaciones):
                print(f"✅ Ruta '{nombre}' completada")
                estado["idx"] = 0
                estado["t0"] = None

        # Si no hay tendencia y estamos dentro de la ventana:
        # simplemente esperamos al próximo ciclo

    # -------------------------------------------------

    def _evaluar_estacion(self, tipo, id_estacion):
        """
        Llama al detector correspondiente según el tipo de ruta.
        """
        if tipo == "descenso":
            return temperatura_en_descenso(self.conn, id_estacion)
        elif tipo == "ascenso":
            return temperatura_en_ascenso(self.conn, id_estacion)
        return False

    # -------------------------------------------------

    def esperar(self):
        """
        Duerme el proceso hasta el próximo ciclo.
        """
        time.sleep(self.intervalo)
