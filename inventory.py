"""
Módulo de gestión de inventario.
"""

import csv
from datetime import datetime, timezone


def _generar_mov_id(state: dict) -> str:
    """
    Genera un identificador consecutivo para movimientos.

    Args:
        state (dict): Diccionario maestro del sistema.

    Returns:
        str: Identificador con formato MOV-001.
    """
    return f"MOV-{len(state['movements']) + 1:03d}"


def _timestamp() -> str:
    """
    Genera una marca temporal UTC en formato ISO.

    Returns:
        str: Timestamp en formato ISO.
    """
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def import_stock(state: dict, file_path: str) -> None:
    """
    Importa materiales desde un archivo CSV y actualiza el inventario.

    Args:
        state (dict): Diccionario maestro.
        file_path (str): Ruta del archivo CSV.
    """
    print(f"\n📂 Importando inventario desde: {file_path}")

    try:
        with open(file_path, encoding="utf-8") as csv_file:
            lector = csv.DictReader(csv_file)

            for fila in lector:
                item_id = fila["item_id"].strip()
                description = fila["description"].strip()
                qty_available = float(fila["qty_available"])
                category = fila["category"].strip()
                unit = fila["unit"].strip()

                if category not in ("RM", "FG"):
                    print(f"❌ Categoría no válida en {item_id}: {category}")
                    continue

                if qty_available < 0:
                    print(f"❌ Stock negativo no permitido en {item_id}.")
                    continue

                state["items"][item_id] = {
                    "description": description,
                    "category": category,
                    "unit": unit
                }


                state["inventory"][item_id] = qty_available

                mov_id = _generar_mov_id(state)
                
                movement = (
                    mov_id,
                    item_id,
                    qty_available,
                    "IN",  
                    _timestamp(),
                    "in-stock"  
                )

                state["movements"].append(movement)

        print("✅ Inventario importado correctamente.")

    except FileNotFoundError:
        print("❌ No existe ese archivo.")

    except ValueError:
        print("❌ Error: alguna cantidad del CSV no es numérica.")

    except KeyError as error:
        print(f"❌ Error: falta una columna obligatoria en el CSV: {error}")


def show_stock(state: dict) -> None:
    """
    Muestra el inventario actual en formato tabular.

    Args:
        state (dict): Diccionario maestro.
    """
    print("\n📦 INVENTARIO ACTUAL")
    print("-" * 70)

    if not state["inventory"]:
        print("No hay materiales cargados.")
        return

    print(f"{'ID':<10} {'DESCRIPCIÓN':<25} {'STOCK':>10} {'CAT':<5} {'UD':<5}")
    print("-" * 70)

    for item_id in sorted(state["inventory"]):
        item = state["items"][item_id]
        qty = state["inventory"][item_id]

        print(
            f"{item_id:<10} "
            f"{item['description']:<25} "
            f"{qty:>10.2f} "
            f"{item['category']:<5} "
            f"{item['unit']:<5}"
        )

    print("-" * 70)
