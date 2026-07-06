"""
Módulo para mostrar el historial de movimientos.
"""


def show_movements(state: dict) -> None:
    """
    Muestra el historial de movimientos registrados.
    """

    print("\n" + "=" * 75)
    print("  HISTORIAL DE MOVIMIENTOS")
    print("=" * 75)

    if not state["movements"]:
        print("No existen movimientos registrados.")
        return

    print(
        f"{'ID':<10}"
        f"{'ITEM':<10}"
        f"{'CANT':>10}"
        f"{'TIPO':>8} "
        f"{'REFERENCIA':>25}"
    )

    print("-" * 75)

    for mov in state["movements"]:

        mov_id, item, qty, tipo, fecha, ref = mov

        print(
            f"{mov_id:<10}"
            f"{item:<10}"
            f"{qty:>10.2f}"
            f"{tipo:>8}"
            f"{ref:>25}"
        )

    print("-" * 75)

def export_operations_log(state: dict, file_path: str = "operations.log") -> None:
    """
    Exporta el historial de movimientos a un archivo de texto tabulado.

    Args:
        state (dict): Diccionario maestro.
        file_path (str): Nombre del archivo de salida.
    """
    with open(file_path, "w", encoding="utf-8") as log_file:
        log_file.write("ID\tITEM\tCANTIDAD\tDIRECCION\tTIMESTAMP\tREFERENCIA\n")

        for mov in state["movements"]:
            mov_id, item_id, qty, direction, ts, ref = mov

            log_file.write(
                f"{mov_id}\t"
                f"{item_id}\t"
                f"{qty:.2f}\t"
                f"{direction}\t"
                f"{ts}\t"
                f"{ref}\n"
            )
