"""
Punto de entrada del sistema de parqueadero.
Importa las funciones desde funciones_parqueadero.py
"""

from funciones_parqueadero import (
    registrar_ingreso,
    registrar_salida,
    generar_cierre,
)


def mostrar_menu():
    print("\n===== SISTEMA DE PARQUEADERO =====")
    print("1. Registrar ingreso de vehículos")
    print("2. Registrar salida de un vehículo")
    print("3. Generar cierre de turno")
    print("4. Salir")


def main():
    vehiculos = []

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            vehiculos = registrar_ingreso(vehiculos)

        elif opcion == "2":
            placa = input("Placa del vehículo que sale: ").strip().upper()
            registrar_salida(vehiculos, placa)

        elif opcion == "3":
            generar_cierre(vehiculos)

        elif opcion == "4":
            print("Cerrando el sistema. ¡Hasta pronto!")
            break

        else:
            print("Opción inválida, intente de nuevo.")


if __name__ == "__main__":
    main()
