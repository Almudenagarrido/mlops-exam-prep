import os

# Read the environment variable
version = os.environ.get("MODELO_VERSION")
if version:
    print(f"Iniciando pipeline para la versión: {version}")
else:
    print("Error: Variable de entorno MODELO_VERSION no encontrada.")