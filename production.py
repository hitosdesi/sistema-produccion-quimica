"""
Módulo de operaciones de producción: consumos y trazabilidad de lotes.
"""

from datetime import datetime, timezone


def _timestamp() -> str:
    """
    Genera una marca temporal UTC.

    Returns:
        str: Timestamp en formato ISO.
    """
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _generate_lot_id(state: dict) -> str:
    """
    Genera un identificador consecutivo de lote.

    Args:
        state (dict): Diccionario maestro.

    Returns:
        str: Identificador con formato LOT-001.
    """
    return f"LOT-{len(state['lots']) + 1:03d}"


def _generate_mov_id(state: dict) -> str:
    """
    Genera un identificador consecutivo de movimiento.

    Args:
        state (dict): Diccionario maestro.

    Returns:
        str: Identificador con formato MOV-001.
    """
    return f"MOV-{len(state['movements']) + 1:03d}"


def consume_material(state: dict, order_id: str, item_id: str, quantity: float) -> None:
    """
    Consume materia prima de una orden en producción.

    Args:
        state (dict): Diccionario maestro.
        order_id (str): Identificador de la orden.
        item_id (str): Identificador del material.
        quantity (float): Cantidad a consumir.
    """
    if order_id not in state["orders"]:
        print("\n❌ La orden no existe.")
        return

    order = state["orders"][order_id]

    if order["status"] != "IN_PROGRESS":
        print("\n❌ La orden debe estar IN_PROGRESS para consumir material.")
        return

    if item_id not in state["items"]:
        print("\n❌ El material no existe en el catálogo.")
        return

    item = state["items"][item_id]

    if item["category"] != "RM":
        print("\n❌ Solo se pueden consumir materias primas (RM).")
        return

    if item_id not in state["inventory"]:
        print("\n❌ El material no existe en inventario.")
        return

    if state["inventory"][item_id] < quantity:
        print("\n❌ Stock insuficiente. Operación cancelada.")
        return

    state["inventory"][item_id] -= quantity

    lot_id = _generate_lot_id(state)
    state["lots"].append({
        "lot_id": lot_id,
        "order_id": order_id,
        "item_id": item_id,
        "qty_used": quantity
    })

    mov_id = _generate_mov_id(state)
    movement = (
        mov_id,
        item_id,
        quantity,
        "OUT",
        _timestamp(),
        f"consume-{order_id}"
    )
    state["movements"].append(movement)

    print(f"\n✅ Consumo registrado correctamente. Lote generado: {lot_id}")


def lot_summary(state: dict, order_id: str) -> None:
    """
    Muestra el resumen de lotes asociados a una orden.

    Args:
        state (dict): Diccionario maestro.
        order_id (str): Identificador de la orden.
    """
    print("\n📦 RESUMEN DE LOTES")
    print("-" * 70)

    encontrados = False

    for lot in state["lots"]:
        if lot["order_id"] == order_id:
            encontrados = True
            item = state["items"][lot["item_id"]]
            print(
                f"{lot['lot_id']:<10} "
                f"{lot['item_id']:<10} "
                f"{item['description']:<25} "
                f"{lot['qty_used']:>10.2f} "
                f"{item['unit']:<5}"
            )

    if not encontrados:
        print("No hay lotes registrados para esa orden.")

    print("-" * 70)
