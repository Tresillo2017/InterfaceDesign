import sys

from PySide6.QtWidgets import QApplication

from controlador.controlador_principal import ControladorPrincipal


def main():
    app = QApplication(sys.argv)
    controlador = ControladorPrincipal()
    controlador.mostrar()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
