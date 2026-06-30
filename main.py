"""
Aplicación CLI para la gestión de una línea de producción química.
"""

from state import init_system


def main() -> None:
    """
    Punto de entrada principal de la aplicación.
    """
    state = init_system()
    print("Sistema iniciado correctamente.")
    print(state)


if __name__ == "__main__":
    main()
