"""
Módulo para mostrar el historial de movimientos.
"""


def show_movements(state: dict) -> None:
    """
    Muestra el historial de movimientos registrados.
    """

    print("\n" + "=" * 75)
    print("📜 HISTORIAL DE MOVIMIENTOS")
    print("=" * 75)

    if not state["movements"]:
        print("No existen movimientos registrados.")
        return

    print(
        f"{'ID':<10}"
        f"{'ITEM':<10}"
        f"{'CANT':>10}"
        f"{'TIPO':>8}"
        f"{'REFERENCIA':>20}"
    )

    print("-" * 75)

    for mov in state["movements"]:

        mov_id, item, qty, tipo, fecha, ref = mov

        print(
            f"{mov_id:<10}"
            f"{item:<10}"
            f"{qty:>10.2f}"
            f"{tipo:>8}"
            f"{ref:>20}"
        )

    print("-" * 75)
