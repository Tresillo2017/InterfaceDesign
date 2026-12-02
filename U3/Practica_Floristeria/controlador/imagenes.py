import shutil
import time
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap

CARPETA = Path(__file__).resolve().parent.parent / "resources"


def ruta_imagen(nombre):
    return CARPETA / nombre


def guardar_imagen(origen):
    """Copia la imagen a resources/ con nombre único y devuelve el nombre guardado."""
    origen = Path(origen)
    CARPETA.mkdir(exist_ok=True)
    nombre = f"{int(time.time() * 1000)}_{origen.name}"
    shutil.copy2(origen, CARPETA / nombre)
    return nombre


def borrar_imagen(nombre):
    if not nombre:
        return
    ruta = ruta_imagen(nombre)
    if ruta.exists():
        ruta.unlink()


def pixmap_escalado(ruta, tamano):
    pixmap = QPixmap(str(ruta))
    if pixmap.isNull():
        return None
    return pixmap.scaled(tamano, Qt.KeepAspectRatio, Qt.SmoothTransformation)
