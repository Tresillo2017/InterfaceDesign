from PySide6.QtWidgets import QDialog

from vista.detalle_ui import Ui_dlgDetalle


class VistaDetalle(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_dlgDetalle()
        self.ui.setupUi(self)
