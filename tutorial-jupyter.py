"""Script de validación para section 3 — Tutorial JupyterLab.

Este script verifica que el entorno virtual y JupyterLab están correctamente instalados.
No ejecuta consultas SQL — solo confirma que jupyter y jupysql están disponibles.
"""

import sys

def main():
    print("🔍 Verificando entorno JupyterLab...\n")

    # 1. Verificar Python
    print(f"1. Python: {sys.version.split()[0]}")

    # 2. Verificar Jupyter
    try:
        import jupyter
        print("2. Jupyter: instalado ✅")
    except ImportError:
        print("2. Jupyter: NO instalado ❌")
        return 1

    # 3. Verificar jupysql
    try:
        import sql
        print("3. jupysql: instalado ✅")
    except ImportError:
        print("3. jupysql: NO instalado ❌")
        return 1

    # 4. Verificar snowflake-connector
    try:
        import snowflake.connector
        print("4. snowflake-connector-python: instalado ✅")
    except ImportError:
        print("4. snowflake-connector-python: NO instalado ❌")
        return 1

    # 5. Verificar snowflake-sqlalchemy
    try:
        import snowflake.sqlalchemy
        print("5. snowflake-sqlalchemy: instalado ✅")
    except ImportError:
        print("5. snowflake-sqlalchemy: NO instalado ❌")
        return 1

    print("\n✅ Todas las dependencias verificadas.")
    print("Para lanzar JupyterLab: source .venv/bin/activate && jupyter lab")
    return 0

if __name__ == "__main__":
    sys.exit(main())
