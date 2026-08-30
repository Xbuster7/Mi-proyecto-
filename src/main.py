"""Punto de entrada de ejemplo del proyecto."""

def saludar(nombre: str) -> str:
    """Devuelve un saludo."""
    return f"Hola, {nombre}!"


def main() -> None:
    print(saludar("estudiante"))


if __name__ == "__main__":
    main()
