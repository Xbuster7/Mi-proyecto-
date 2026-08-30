"""Pruebas de ejemplo para el proyecto."""

from src.main import saludar


def test_saludar():
    assert saludar("Ana") == "Hola, Ana!"
    assert "estudiante" in saludar("estudiante")
