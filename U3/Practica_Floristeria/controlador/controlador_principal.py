from functools import partial

from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import (QHBoxLayout, QHeaderView, QLabel, QMessageBox,
                               QPushButton, QTableWidgetItem, QWidget)

from controlador.controlador_detalle import ControladorDetalle
from controlador.controlador_formulario import ControladorFormulario
from controlador.imagenes import borrar_imagen, pixmap_escalado, ruta_imagen
from modelo.producto import Producto
from vista.vista_principal import VistaPrincipal

TAM_IMAGEN = QSize(150, 110)
ALTO_FILA = 120
ANCHO_ACCIONES = 150
BOTONES = [  # (texto, tooltip, color, método)
    ("👁", "Ver producto", "#76B9B7", "ver_producto"),
    ("✎", "Modificar producto", "#F4A261", "modificar_producto"),
    ("🗑", "Borrar producto", "#D9534F", "borrar_producto"),
]


class ControladorPrincipal:
    def __init__(self):
        self.vista = VistaPrincipal()
        ui = self.vista.ui
        cab = ui.tablaProductos.horizontalHeader()
        cab.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        cab.setSectionResizeMode(1, QHeaderView.Stretch)
        cab.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        # ResizeToContents no cuenta los widgets de celda: ancho fijo para los 3 botones
        cab.setSectionResizeMode(3, QHeaderView.Fixed)
        ui.tablaProductos.setColumnWidth(3, ANCHO_ACCIONES)
        ui.btnNuevoProducto.clicked.connect(self.nuevo_producto)
        ui.txtBuscar.textChanged.connect(self.cargar_productos)
        self.cargar_productos()

    def mostrar(self):
        self.vista.show()

    def cargar_productos(self):
        tabla = self.vista.ui.tablaProductos
        productos = Producto.listar(self.vista.ui.txtBuscar.text())
        tabla.setRowCount(0)
        for producto in productos:
            fila = tabla.rowCount()
            tabla.insertRow(fila)
            tabla.setRowHeight(fila, ALTO_FILA)
            tabla.setCellWidget(fila, 0, self._celda_imagen(producto))
            tabla.setItem(fila, 1, QTableWidgetItem(producto.titulo))
            tabla.setItem(fila, 2, QTableWidgetItem(producto.categoria))
            tabla.setCellWidget(fila, 3, self._celda_botones(producto.id_producto))
        self.vista.ui.statusbar.showMessage(f"{len(productos)} producto(s)")

    def _celda_imagen(self, producto):
        etiqueta = QLabel()
        etiqueta.setAlignment(Qt.AlignCenter)
        pixmap = pixmap_escalado(ruta_imagen(producto.imagen), TAM_IMAGEN)
        if pixmap is None:
            etiqueta.setText("Sin imagen")
        else:
            etiqueta.setPixmap(pixmap)
        return etiqueta

    def _celda_botones(self, id_producto):
        contenedor = QWidget()
        layout = QHBoxLayout(contenedor)
        layout.setContentsMargins(8, 2, 8, 2)
        for texto, tooltip, color, metodo in BOTONES:
            boton = QPushButton(texto)
            boton.setToolTip(tooltip)
            boton.setFixedSize(34, 34)
            boton.setStyleSheet(
                f"background-color:{color}; color:white; border-radius:8px; font-size:16px;")
            boton.clicked.connect(partial(getattr(self, metodo), id_producto))
            layout.addWidget(boton)
        return contenedor

    def nuevo_producto(self):
        self.controlador_formulario = ControladorFormulario()
        self.controlador_formulario.mostrar()
        self.cargar_productos()

    def ver_producto(self, id_producto):
        producto = Producto.seleccionarById(id_producto)
        if producto is not None:
            self.controlador_detalle = ControladorDetalle(producto)
            self.controlador_detalle.mostrar()

    def modificar_producto(self, id_producto):
        producto = Producto.seleccionarById(id_producto)
        if producto is not None:
            self.controlador_formulario = ControladorFormulario(producto)
            self.controlador_formulario.mostrar()
            self.cargar_productos()

    def borrar_producto(self, id_producto):
        producto = Producto.seleccionarById(id_producto)
        if producto is None:
            return
        respuesta = QMessageBox.question(
            self.vista, "Eliminar producto",
            f'¿Seguro que deseas eliminar el producto "{producto.titulo}"?',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if respuesta != QMessageBox.Yes:
            return
        if Producto.borrar(id_producto):
            borrar_imagen(producto.imagen)
            QMessageBox.information(self.vista, "Producto borrado",
                                    "El producto se ha borrado correctamente")
            self.cargar_productos()
        else:
            QMessageBox.warning(self.vista, "Error al borrar",
                                "El producto no se ha podido borrar")
