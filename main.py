# main.py

from motor import Motor

def main():
    print("🚀 Iniciando sistema de monitoreo térmico")

    motor = Motor()

    while True:
        try:
            motor.step()
            motor.esperar()
        except Exception as e:
            # Evita que el sistema muera ante un error puntual
            print(f"❌ Error inesperado: {e}")
            motor.esperar()


if __name__ == "__main__":
    main()
