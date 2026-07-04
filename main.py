"""
Aplicación CLI para la gestión de una línea de producción química.

Autor: Desiderio Hitos
Asignatura: Fundamentos de Programación - UTAMED
"""
from logger import show_movements, export_operations_log
from logger import show_movements
from inventory import import_stock, show_stock
from orders import import_orders, new_order, advance_order, close_order, show_orders
from production import consume_material, lot_summary
from state import init_system
from utils import pedir_float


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
    print("9. Mostrar órdenes")
    print("10. Resumen de lotes")
    print("11. Historial de movimientos")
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
                if state is None:
                    print("\n❌ Primero debe inicializar el sistema.")
                else:
                    ruta = input("\nRuta del archivo JSON: ")
                    import_orders(state, ruta)

            case "5":
                if state is None:
                    print("\n❌ Primero debe inicializar el sistema.")
                else:
                    producto = input("Producto: ")
                    cantidad = pedir_float("Cantidad: ")
                    new_order(state, producto, cantidad)

            case "6":
                if state is None:
                    print("\n❌ Primero debe inicializar el sistema.")
                else:
                    orden = input("ID Orden: ")
                    advance_order(state, orden)

            case "7":
                if state is None:
                    print("\n❌ Primero debe inicializar el sistema.")
                else:
                    orden = input("ID Orden: ")
                    material = input("ID Material: ")
                    cantidad = pedir_float("Cantidad: ")
                    consume_material(state, orden, material, cantidad)

            case "8":
                if state is None:
                    print("\n❌ Primero debe inicializar el sistema.")
                else:
                    orden = input("ID Orden: ")
                    close_order(state, orden)

            case "9":
                if state is None:
                    print("\n❌ Primero debe inicializar el sistema.")
                else:
                    show_orders(state)

            case "10":
                if state is None:
                    print("\n❌ Primero debe inicializar el sistema.")
                else:
                    orden = input("ID Orden: ")
                    lot_summary(state, orden)

            case "11":
                if state is None:
                    print("\n❌ Primero debe inicializar el sistema.")
                else:
                    show_movements(state)
            case "0":
                if state is not None:
                    export_operations_log(state)
                    print("\n✅ Historial exportado a operations.log")

               print("\n Cerrando aplicación...")
               break

            case _:
                print("\n❌ Opción no válida.")


if __name__ == "__main__":
    main()
