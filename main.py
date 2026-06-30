"""
Aplicación CLI para la gestión de una línea de producción química.

Autor: Desiderio Hitos
Asignatura: Fundamentos de Programación - UTAMED
"""

from state import init_system
from inventory import import_stock, show_stock

def mostrar_menu() -> None:
    """
    Muestra el menú principal de la aplicación.
    """
    print("\n" + "=" * 50)
    print("🏭 SISTEMA DE GESTIÓN DE PRODUCCIÓN QUÍMICA")
    print("=" * 50)
    print("1. Inicializar sistema")
    print("2. Importar inventario (CSV)")
    print("3. Mostrar inventario")
    print("4. Importar órdenes (JSON)")
    print("5. Crear nueva orden")
    print("6. Iniciar orden")
    print("7. Consumir materia prima")
    print("8. Cerrar orden")
    print("9. Resumen de lotes")
    print("10. Historial de movimientos")
    print("0. Salir")
    print("=" * 50)


def main() -> None:
    """
    Función principal de la aplicación.
    """
    state = None

    while True:

        mostrar_menu()

        opcion = input("Seleccione una opción: ")

        match opcion:

            case "1":
                state = init_system()
                print("\n✅ Sistema inicializado correctamente.")

            case "2":
                if state is None:
                    print("\n❌ Primero debe inicializar el sistema.")
                else:
                    ruta = input("\nRuta del archivo CSV: ")
                    import_stock(state, ruta)

            case "3":
                if state is None:
                    print("\n❌ Primero debe inicializar el sistema.")
                else:
                    show_stock(state)

            case "4":
                print("\n🚧 Función en desarrollo...")

            case "5":
                print("\n🚧 Función en desarrollo...")

            case "6":
                print("\n🚧 Función en desarrollo...")

            case "7":
                print("\n🚧 Función en desarrollo...")

            case "8":
                print("\n🚧 Función en desarrollo...")

            case "9":
                print("\n🚧 Función en desarrollo...")

            case "10":
                print("\n🚧 Función en desarrollo...")

            case "0":
                print("\n👋 Cerrando aplicación...")
                break

            case _:
                print("\n❌ Opción no válida.")


if __name__ == "__main__":
    main()
