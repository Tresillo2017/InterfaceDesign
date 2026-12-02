"""Genera las capturas de la memoria usando los controladores reales y la BBDD.

Uso (con MySQL arrancado y floristeria.sql importado):
    QT_QPA_PLATFORM=offscreen uv run python capturas.py

Recorre el flujo completo (alta, ver, modificar, buscar, borrar) y comprueba
cada paso contra la base de datos.
"""

import os
import shutil
import tempfile
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QPointF, Qt
from PySide6.QtGui import QColor, QImage, QPainter
from PySide6.QtWidgets import QApplication, QMessageBox

from controlador import imagenes
from controlador.controlador_detalle import ControladorDetalle
from controlador.controlador_formulario import ControladorFormulario
from controlador.controlador_principal import ControladorPrincipal
from modelo.conexion import ConexionDB
from modelo.producto import Producto

SALIDA = Path(__file__).with_name("capturas")
RECURSOS = Path(__file__).with_name("resources")


def dibujar_margaritas(destino: Path) -> None:
    """Dibuja una imagen sencilla de margaritas violeta (imagen de ejemplo)."""
    img = QImage(400, 300, QImage.Format_RGB32)
    img.fill(QColor("#3F7A3A"))
    p = QPainter(img)
    p.setRenderHint(QPainter.Antialiasing)
    centros = [(110, 110), (270, 90), (200, 210), (60, 240), (340, 230)]
    for cx, cy in centros:
        p.setBrush(QColor("#B57EDC"))
        p.setPen(Qt.NoPen)
        for k in range(12):
            p.save()
            p.translate(QPointF(cx, cy))
            p.rotate(k * 30)
            p.drawEllipse(QPointF(0, -38), 11, 30)
            p.restore()
        p.setBrush(QColor("#2B3A9E"))
        p.drawEllipse(QPointF(cx, cy), 14, 14)
    p.end()
    img.save(str(destino))


def vaciar_tabla() -> None:
    conexion = ConexionDB.conectar()
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM producto")
    cursor.execute("ALTER TABLE producto AUTO_INCREMENT = 1")
    conexion.commit()
    cursor.close()
    conexion.close()


def guardar(nombre: str, ventana) -> None:
    ventana.grab().save(str(SALIDA / nombre))
    print("captura:", nombre)


def main() -> None:
    app = QApplication([])
    SALIDA.mkdir(exist_ok=True)
    RECURSOS.mkdir(exist_ok=True)
    muestra = RECURSOS / "margaritas.png"
    dibujar_margaritas(muestra)  # imagen del producto de ejemplo del .sql

    # Los cuadros de aviso no deben bloquear el script
    mensajes = []
    QMessageBox.information = staticmethod(lambda *a, **k: mensajes.append(a[2]))
    QMessageBox.warning = staticmethod(lambda *a, **k: mensajes.append(a[2]))
    QMessageBox.question = staticmethod(lambda *a, **k: QMessageBox.Yes)

    carpeta_original = Path(tempfile.mkdtemp())
    origen = carpeta_original / "img_1.JPG"
    dibujar_margaritas(origen)

    vaciar_tabla()
    for hijo in RECURSOS.iterdir():
        if hijo.name != "margaritas.png":
            hijo.unlink()

    # 1. Página principal vacía
    principal = ControladorPrincipal()
    principal.vista.resize(1240, 600)
    guardar("01_principal_vacia.png", principal.vista)

    # 2. Formulario de alta
    formulario = ControladorFormulario()
    formulario.vista.resize(1250, 600)
    guardar("02_formulario_alta.png", formulario.vista)

    # 2b. Validación: enviar vacío debe avisar y no insertar
    formulario.guardar()
    assert mensajes[-1] == "El título es obligatorio", mensajes
    assert Producto.listar() == []

    # 3. Alta de un producto
    ui = formulario.vista.ui
    ui.txtTitulo.setText("Ramo de margaritas")
    ui.cmbCategoria.setCurrentText("Ramo")
    ui.txtPrecio.setText("23")
    ui.txtContenido.setPlainText("Docena de margaritas violeta")
    formulario.ruta_nueva = str(origen)
    ui.txtImagen.setText("img_1.JPG")
    formulario.guardar()
    assert mensajes[-1] == "El producto se ha guardado correctamente"
    productos = Producto.listar()
    assert len(productos) == 1 and productos[0].precio == 23.0
    producto = productos[0]
    assert (RECURSOS / producto.imagen).exists()

    principal.cargar_productos()
    guardar("03_principal_con_producto.png", principal.vista)

    # 4. Ver producto
    detalle = ControladorDetalle(Producto.seleccionarById(producto.id_producto))
    detalle.vista.resize(930, 600)
    guardar("04_detalle.png", detalle.vista)

    # 5. Modificar producto
    edicion = ControladorFormulario(Producto.seleccionarById(producto.id_producto))
    edicion.vista.resize(1250, 590)
    edicion.vista.ui.txtPrecio.setText("25,50")
    guardar("05_formulario_edicion.png", edicion.vista)
    edicion.guardar()
    assert mensajes[-1] == "El producto se ha modificado correctamente"
    assert Producto.seleccionarById(producto.id_producto).precio == 25.5

    # 6. Búsqueda
    principal.vista.ui.txtBuscar.setText("Ram")
    assert len(Producto.listar("Ram")) == 1
    guardar("06_busqueda.png", principal.vista)
    principal.vista.ui.txtBuscar.setText("zzz")
    assert principal.vista.ui.tablaProductos.rowCount() == 0
    principal.vista.ui.txtBuscar.setText("")

    # 7. Borrar producto
    principal.borrar_producto(producto.id_producto)
    assert Producto.listar() == []
    assert not (RECURSOS / producto.imagen).exists()
    guardar("07_tras_borrar.png", principal.vista)

    # Deja la BBDD y los recursos como en la entrega (producto de ejemplo)
    conexion = ConexionDB.conectar()
    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO producto (titulo, categoria, precio, contenido, imagen) "
        "VALUES ('Ramo de margaritas','Ramo',23.00,'Docena de margaritas violeta','margaritas.png')")
    conexion.commit()
    cursor.close()
    conexion.close()
    shutil.rmtree(carpeta_original)
    print("OK: todo el flujo CRUD comprobado")
    del app


if __name__ == "__main__":
    main()
