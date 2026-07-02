"""
Funciones auxiliares de la aplicación.
"""


def pedir_float(mensaje: str) -> float:
    """
    Solicita un número hasta que el usuario introduzca un valor válido.
    """

    while True:

        valor = input(mensaje).strip()

        try:

            numero = float(valor)

            if numero <= 0:
                print("❌ La cantidad debe ser mayor que cero.")
                continue

            return numero

        except ValueError:
            print("❌ Introduzca un número válido.")
