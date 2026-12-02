from PySide6.QtWidgets import QDialog

from vista.formulario_ui import Ui_dlgFormulario


class VistaFormulario(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_dlgFormulario()
        self.ui.setupUi(self)
