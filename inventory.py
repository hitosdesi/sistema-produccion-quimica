"""
Módulo de gestión de inventario.
"""

import csv


def import_stock(state: dict, file_path: str) -> None:
    """
    Importa un archivo CSV de inventario.

    Args:
        state (dict): Diccionario maestro.
        file_path (str): Ruta del archivo CSV.
    """

    print(f"\n📂 Leyendo archivo: {file_path}\n")

    try:

        with open(file_path, encoding="utf-8") as csv_file:

            lector = csv.DictReader(csv_file)

            for fila in lector:

                print(fila)

    except FileNotFoundError:

        print("❌ No existe ese archivo.")

    except Exception as error:

        print(f"❌ Error: {error}")


def show_stock(state: dict) -> None:
    """
    Muestra el inventario actual.
    """

    print("\n📦 INVENTARIO ACTUAL")

    if not state["inventory"]:

        print("No hay materiales cargados.")
        return

    print(state["inventory"])
