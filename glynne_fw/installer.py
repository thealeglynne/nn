import zipfile
import os
import sys
from pathlib import Path

def descargar_framework(destino="."):
    """
    Extrae el zip que está dentro del paquete.
    """
    zip_path = Path(__file__).parent / "glynne_Agents.zip"
    
    if not zip_path.exists():
        print("No se encontró el zip dentro del paquete.")
        sys.exit(1)
    
    with zipfile.ZipFile(zip_path, "r") as zf:
        print("Descomprimiendo framework...")
        zf.extractall(destino)
    
    print(f"Framework instalado en {os.path.abspath(destino)}")
