from notificador import enviar_mensaje


if __name__ == "__main__":
    mensaje = (
        "🧪 Prueba de alertas\n"
        "✅ El bot está funcionando correctamente\n"
        "📡 Canal conectado con éxito"
    )

    resp = enviar_mensaje(mensaje)
    print("Mensaje enviado OK")
    print(resp)