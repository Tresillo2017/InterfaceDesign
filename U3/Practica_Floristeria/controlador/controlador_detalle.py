from controlador.imagenes import pixmap_escalado, ruta_imagen
from vista.vista_detalle import VistaDetalle


class ControladorDetalle:
    def __init__(self, producto):
        self.vista = VistaDetalle()
        self.producto = producto
        self.vista.ui.btnCerrar.clicked.connect(self.vista.reject)
        self.cargar_datos()

    def cargar_datos(self):
        ui = self.vista.ui
        ui.lblTitulo.setText(self.producto.titulo)
        ui.lblCategoria.setText(self.producto.categoria)
        ui.lblPrecio.setText(f"{self.producto.precio:g}€")
        ui.lblContenido.setText(self.producto.contenido)
        pixmap = pixmap_escalado(ruta_imagen(self.producto.imagen), ui.lblImagen.size())
        if pixmap is not None:
            ui.lblImagen.setPixmap(pixmap)

    def mostrar(self):
        self.vista.exec()
