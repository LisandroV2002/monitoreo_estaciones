# rutas.py

RUTAS = [
    {
        "nombre": "Frio Sur-Norte",
        "tipo": "descenso",

        # Orden de propagación
        "estaciones": [
            26,  # Martin del Loyola
            38,  # Union
            5,   # Batavia
            86,  # Varela
            1,   # Alto Pelado
            85   # Donovan
        ],

        # Distancia DESDE la estación anterior (km)
        # El primer valor no se usa (origen)
        "distancias_km": [
            0,    # Loyola (inicio)
            45,   # Loyola → Union
            35,   # Union → Batavia
            75,   # Batavia → Varela
            40,   # Varela → Alto Pelado
            55    # Alto Pelado → Donovan
        ],

        # Parámetros físicos
        "velocidad_kmh": 40,
        "ventana_min": 20,

        # Alertas opcionales
        "alertas": {
            5:  "Aprox. 3 horas puede llegar una helada",
            1:  "Aprox. 1 hora puede llegar una helada",
            85: "Helada confirmada en Donovan"
        }
    }
]
