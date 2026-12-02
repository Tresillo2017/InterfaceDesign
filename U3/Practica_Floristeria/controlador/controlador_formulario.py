from PySide6.QtWidgets import QFileDialog, QMessageBox

from controlador.imagenes import borrar_imagen, guardar_imagen
from modelo.producto import CATEGORIAS, Producto
from vista.vista_formulario import VistaFormulario


class ControladorFormulario:
    def __init__(self, producto=None):
        self.vista = VistaFormulario()
        self.producto = producto
        self.ruta_nueva = None  # ruta de una imagen elegida por el usuario (aún sin copiar)
        ui = self.vista.ui
        ui.cmbCategoria.addItem("Seleccione Categoría")
        ui.cmbCategoria.addItems(CATEGORIAS)
        if producto is not None:
            self.vista.setWindowTitle("Modificar producto")
            ui.btnGuardar.setText("Editar")
            ui.txtTitulo.setText(producto.titulo)
            ui.cmbCategoria.setCurrentText(producto.categoria)
            ui.txtPrecio.setText(f"{producto.precio:g}")
            ui.txtContenido.setPlainText(producto.contenido)
            ui.txtImagen.setText(producto.imagen)
        ui.btnCancelar.clicked.connect(self.vista.reject)
        ui.btnGuardar.clicked.connect(self.guardar)
        ui.btnSelImagen.clicked.connect(self.seleccionar_imagen)

    def mostrar(self):
        return self.vista.exec()

    def seleccionar_imagen(self):
        ruta, _ = QFileDialog.getOpenFileName(
            self.vista, "Seleccionar imagen", "", "Imágenes (*.png *.jpg *.jpeg)")
        if ruta:
            self.ruta_nueva = ruta
            self.vista.ui.txtImagen.setText(ruta)

    def _aviso(self, mensaje, campo):
        QMessageBox.warning(self.vista, "Datos incompletos", mensaje)
        campo.setFocus()
        return None

    def _leer_datos(self):
        """Valida el formulario. Devuelve (titulo, categoria, precio, contenido) o None."""
        ui = self.vista.ui
        titulo = ui.txtTitulo.text().strip()
        contenido = ui.txtContenido.toPlainText().strip()
        if not titulo:
            return self._aviso("El título es obligatorio", ui.txtTitulo)
        if ui.cmbCategoria.currentIndex() == 0:
            return self._aviso("Debe seleccionar una categoría", ui.cmbCategoria)
        try:
            precio = float(ui.txtPrecio.text().strip().replace(",", "."))
            if precio < 0:
                raise ValueError
        except ValueError:
            return self._aviso("El precio debe ser un número válido", ui.txtPrecio)
        if not contenido:
            return self._aviso("Debe indicar el contenido", ui.txtContenido)
        if self.producto is None and self.ruta_nueva is None:
            return self._aviso("Debe indicar una imagen", ui.txtImagen)
        return titulo, ui.cmbCategoria.currentText(), precio, contenido

    def guardar(self):
        datos = self._leer_datos()
        if datos is None:
            return
        titulo, categoria, precio, contenido = datos
        imagen_anterior = self.producto.imagen if self.producto else None
        imagen = guardar_imagen(self.ruta_nueva) if self.ruta_nueva else imagen_anterior
        producto = Producto(
            id_producto=self.producto.id_producto if self.producto else None,
            titulo=titulo, categoria=categoria, precio=precio,
            contenido=contenido, imagen=imagen)
        accion = "modificar" if self.producto else "guardar"
        try:
            ok = Producto.modificar(producto) if self.producto else Producto.insertar(producto)
        except Exception as error:
            ok = False
            print("Error de BBDD:", error)
        if not ok:
            if self.ruta_nueva:
                borrar_imagen(imagen)  # no dejar la copia huérfana
            QMessageBox.warning(self.vista, f"Error al {accion}",
                                f"El producto no se ha podido {accion}")
            return
        if self.ruta_nueva and imagen_anterior:
            borrar_imagen(imagen_anterior)
        QMessageBox.information(
            self.vista, "Producto " + ("modificado" if self.producto else "guardado"),
            f"El producto se ha {'modificado' if self.producto else 'guardado'} correctamente")
        self.vista.accept()
