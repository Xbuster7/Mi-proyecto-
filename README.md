# Mi-proyecto-

Plantilla base de proyecto para la universidad. Estructura limpia, lista para
empezar cualquier práctica o proyecto con Python.

## Estructura

```
Mi-proyecto-/
├── src/            # Código fuente
│   └── main.py     # Punto de entrada de ejemplo
├── tests/          # Pruebas automatizadas
│   └── test_main.py
├── docs/           # Documentación del proyecto
├── requirements.txt# Dependencias de Python
├── .gitignore      # Archivos que NO se suben a git
└── README.md       # Este archivo
```

## Requisitos

- Python 3.10+
- pip

## Uso

```bash
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar
python -m src.main

# Ejecutar pruebas
python -m pytest tests/
```

## Cómo empezar

1. Renombra la carpeta `src/` y `main.py` según tu proyecto.
2. Escribe tu código en `src/`.
3. Añade dependencias en `requirements.txt`.
4. Documenta en `docs/`.
