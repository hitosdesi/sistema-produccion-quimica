"""
Módulo de gestión de inventario.
"""


def import_stock(state: dict, file_path: str) -> None:
    """
    Importa el inventario desde un archivo CSV.

    Args:
        state (dict): Diccionario maestro del sistema.
        file_path (str): Ruta del archivo CSV.
    """
    print(f"\n📂 Importando inventario desde: {file_path}")
    print("🚧 Función import_stock en desarrollo.")


def show_stock(state: dict) -> None:
    """
    Muestra el inventario actual del sistema.

    Args:
        state (dict): Diccionario maestro del sistema.
    """
    print("\n📦 INVENTARIO ACTUAL")

    if not state["inventory"]:
        print("No hay materiales cargados.")
        return

    print("🚧 Función show_stock en desarrollo.")
