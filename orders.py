"""
Módulo de gestión de órdenes de producción.
"""
import json
from datetime import datetime, timezone


def _timestamp() -> str:
    """
    Devuelve la fecha y hora actual en formato ISO UTC.

    Returns:
        str: Marca temporal UTC.
    """
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _generate_order_id(state: dict) -> str:
    """
    Genera un identificador único para una orden.

    Args:
        state (dict): Diccionario maestro.

    Returns:
        str: Identificador con formato ORD-001.
    """
    return f"ORD-{len(state['orders']) + 1:03d}"


def import_orders(state: dict, file_path: str) -> None:
    """
    Importa órdenes desde un archivo JSON.

    Args:
        state (dict): Diccionario maestro.
        file_path (str): Ruta del archivo JSON.
    """
    try:
        with open(file_path, encoding="utf-8") as json_file:
            data = json.load(json_file)

        for order_data in data["orders"]:
            order_id = order_data["order_id"].strip()
            product_id = order_data["product_id"].strip()
            qty = float(order_data["qty"])

            if product_id not in state["items"]:
                print(f"❌ Producto no encontrado: {product_id}")
                continue

            if state["items"][product_id]["category"] != "FG":
                print(f"❌ El producto {product_id} no es producto final FG.")
                continue

            if qty <= 0:
                print(f"❌ Cantidad no válida en {order_id}.")
                continue

            state["orders"][order_id] = {
                "product_id": product_id,
                "qty": qty,
                "status": "PENDING",
                "start_ts": None,
                "end_ts": None
            }

            print(f"✅ Orden {order_id} importada correctamente.")

    except FileNotFoundError:
        print("❌ No existe el archivo JSON.")

    except json.JSONDecodeError:
        print("❌ El archivo JSON no tiene un formato válido.")

    except KeyError as error:
        print(f"❌ Falta una clave obligatoria en el JSON: {error}")

    except ValueError:
        print("❌ Alguna cantidad del JSON no es numérica.")


def new_order(state: dict, product_id: str, quantity: float) -> None:
    """
    Crea una nueva orden de producción.
    """
    order_id = _generate_order_id(state)

    state["orders"][order_id] = {
        "product_id": product_id,
        "qty": quantity,
        "status": "PENDING",
        "start_ts": None,
        "end_ts": None
    }

    print(f"\n✅ Orden {order_id} creada correctamente.")


def advance_order(state: dict, order_id: str) -> None:
    """
    Inicia una orden de producción pendiente.

    Args:
        state (dict): Diccionario maestro.
        order_id (str): Identificador de la orden.
    """
    if order_id not in state["orders"]:
        print("\n❌ La orden no existe.")
        return

    order = state["orders"][order_id]

    if order["status"] != "PENDING":
        print("\n❌ Solo se pueden iniciar órdenes pendientes.")
        return

    order["status"] = "IN_PROGRESS"
    order["start_ts"] = _timestamp()

    print(f"\n✅ Orden {order_id} iniciada correctamente.")


def close_order(state: dict, order_id: str) -> None:
    """
    Cierra una orden de producción si cumple las condiciones de consumo.

    Args:
        state (dict): Diccionario maestro.
        order_id (str): Identificador de la orden.
    """
    if order_id not in state["orders"]:
        print("\n❌ La orden no existe.")
        return

    order = state["orders"][order_id]

    if order["status"] != "IN_PROGRESS":
        print("\n❌ Solo se pueden cerrar órdenes en producción.")
        return

    total_consumido = 0.0

    for lot in state["lots"]:
        if lot["order_id"] == order_id:
            total_consumido += lot["qty_used"]

    if total_consumido < order["qty"]:
        print("\n❌ No se puede cerrar la orden.")
        print(f"Consumo registrado: {total_consumido:.2f}")
        print(f"Cantidad planificada: {order['qty']:.2f}")
        return

    product_id = order["product_id"]

    if product_id not in state["inventory"]:
        state["inventory"][product_id] = 0.0

    state["inventory"][product_id] += order["qty"]

    mov_id = f"MOV-{len(state['movements']) + 1:03d}"

    movement = (
        mov_id,
        product_id,
        order["qty"],
        "IN",
        _timestamp(),
        f"close-order-{order_id}"
    )

    state["movements"].append(movement)

    order["status"] = "COMPLETED"
    order["end_ts"] = _timestamp()

    print(f"\n✅ Orden {order_id} cerrada correctamente.")
    print(f"✅ Producto final ingresado en inventario: {product_id} +{order['qty']:.2f}")


def show_orders(state: dict) -> None:
    """
    Muestra todas las órdenes de producción.

    Args:
        state (dict): Diccionario maestro.
    """
    print("\n" + "=" * 60)
    print("📋 ÓRDENES DE PRODUCCIÓN")
    print("=" * 60)

    if not state["orders"]:
        print("No existen órdenes registradas.")
        return

    print(
        f"{'ID':<10} {'PRODUCTO':<12} {'CANTIDAD':>10} "
        f"{'ESTADO':>15} {'INICIO':>22} {'FIN':>22}"
    )
    print("-" * 95)

    for order_id, order in state["orders"].items():
        print(
            f"{order_id:<10}"
            f"{order['product_id']:<12}"
            f"{order['qty']:>10.2f}"
            f"{order['status']:>15}"
            f"{str(order['start_ts']):>22}"
            f"{str(order['end_ts']):>22}"
        )

    print("-" * 95)
