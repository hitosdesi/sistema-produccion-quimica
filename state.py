"""
Módulo encargado de crear el diccionario maestro del sistema.
"""


def init_system() -> dict:
    """
    Inicializa el estado completo del sistema en memoria.

    Returns:
        dict: Diccionario maestro con items, inventory, orders, lots y movements.
    """
    return {
        "items": {},
        "inventory": {},
        "orders": {},
        "lots": [],
        "movements": []
    }
