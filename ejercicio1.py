import sys
import os

print("--- Ejercicio 1 ---")
# 1. Mostrar la versión
print(f"Versión de Python: {sys.version}")

# 2. Mostrar la ruta donde está instalado
print(f"Ruta del ejecutable: {sys.executable}")

# 3. Mostrar variables de entorno (PATH)
print(f"Variable de entorno PATH: {os.environ.get('PATH')}")