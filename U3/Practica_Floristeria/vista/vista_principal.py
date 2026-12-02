from PySide6.QtWidgets import QMainWindow

from vista.principal_ui import Ui_MainWindow


class VistaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
