"""
Módulo de gestión de órdenes de producción.
"""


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
    """
    print(f"\n📂 Importando órdenes desde: {file_path}")
    print("🚧 Función import_orders en desarrollo.")


def new_order(state: dict, product_id: str, quantity: float) -> None:
    """
    Crea una nueva orden de producción.
    """

    order_id = _generate_order_id(state)

    state["orders"][order_id] = {
        "product_id": product_id,
        "quantity": quantity,
        "status": "PENDING"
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

    print(f"\n✅ Orden {order_id} iniciada correctamente.")
   

def close_order(state: dict, order_id: str) -> None:
    """
    Cierra una orden de producción.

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

    order["status"] = "COMPLETED"

    print(f"\n✅ Orden {order_id} cerrada correctamente.")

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

    print(f"{'ID':<10} {'PRODUCTO':<12} {'CANTIDAD':>10} {'ESTADO':>15}")
    print("-" * 60)

    for order_id, order in state["orders"].items():

        print(
            f"{order_id:<10}"
            f"{order['product_id']:<12}"
            f"{order['quantity']:>10.2f}"
            f"{order['status']:>15}"
        )

    print("-" * 60)
