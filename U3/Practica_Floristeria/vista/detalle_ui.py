# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'detalle.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QFormLayout, QHBoxLayout,
    QLabel, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_dlgDetalle(object):
    def setupUi(self, dlgDetalle):
        if not dlgDetalle.objectName():
            dlgDetalle.setObjectName(u"dlgDetalle")
        dlgDetalle.resize(700, 480)
        dlgDetalle.setStyleSheet(u"QDialog { background-color: #F1F8F2; }\n"
"QLabel { color: #14806F; font-size: 15px; }\n"
"QLabel#lblTitulo { font-size: 22px; }\n"
"QLabel#lblContenidoTitulo { font-size: 20px; font-weight: 700; }\n"
"QLabel#lblCategoriaTxt, QLabel#lblPrecioTxt { font-weight: 700; }\n"
"QLabel#lblContenido { color: #111; font-size: 13px; }\n"
"QPushButton { background-color: #20726A; color: white; font-weight: 600; border-radius: 6px; padding: 8px 20px; }")
        self.layoutRaiz = QVBoxLayout(dlgDetalle)
        self.layoutRaiz.setObjectName(u"layoutRaiz")
        self.layoutCabecera = QHBoxLayout()
        self.layoutCabecera.setObjectName(u"layoutCabecera")
        self.lblImagen = QLabel(dlgDetalle)
        self.lblImagen.setObjectName(u"lblImagen")
        self.lblImagen.setMinimumSize(QSize(210, 165))
        self.lblImagen.setMaximumSize(QSize(210, 165))
        self.lblImagen.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.layoutCabecera.addWidget(self.lblImagen)

        self.layoutDatos = QVBoxLayout()
        self.layoutDatos.setObjectName(u"layoutDatos")
        self.lblTitulo = QLabel(dlgDetalle)
        self.lblTitulo.setObjectName(u"lblTitulo")

        self.layoutDatos.addWidget(self.lblTitulo)

        self.formDatos = QFormLayout()
        self.formDatos.setObjectName(u"formDatos")
        self.lblCategoriaTxt = QLabel(dlgDetalle)
        self.lblCategoriaTxt.setObjectName(u"lblCategoriaTxt")

        self.formDatos.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lblCategoriaTxt)

        self.lblCategoria = QLabel(dlgDetalle)
        self.lblCategoria.setObjectName(u"lblCategoria")

        self.formDatos.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lblCategoria)

        self.lblPrecioTxt = QLabel(dlgDetalle)
        self.lblPrecioTxt.setObjectName(u"lblPrecioTxt")

        self.formDatos.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lblPrecioTxt)

        self.lblPrecio = QLabel(dlgDetalle)
        self.lblPrecio.setObjectName(u"lblPrecio")

        self.formDatos.setWidget(1, QFormLayout.ItemRole.FieldRole, self.lblPrecio)


        self.layoutDatos.addLayout(self.formDatos)

        self.esp1 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutDatos.addItem(self.esp1)


        self.layoutCabecera.addLayout(self.layoutDatos)


        self.layoutRaiz.addLayout(self.layoutCabecera)

        self.lblContenidoTitulo = QLabel(dlgDetalle)
        self.lblContenidoTitulo.setObjectName(u"lblContenidoTitulo")

        self.layoutRaiz.addWidget(self.lblContenidoTitulo)

        self.lblContenido = QLabel(dlgDetalle)
        self.lblContenido.setObjectName(u"lblContenido")
        self.lblContenido.setWordWrap(True)
        self.lblContenido.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.layoutRaiz.addWidget(self.lblContenido)

        self.esp2 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layoutRaiz.addItem(self.esp2)

        self.btnCerrar = QPushButton(dlgDetalle)
        self.btnCerrar.setObjectName(u"btnCerrar")

        self.layoutRaiz.addWidget(self.btnCerrar)


        self.retranslateUi(dlgDetalle)

        QMetaObject.connectSlotsByName(dlgDetalle)
    # setupUi

    def retranslateUi(self, dlgDetalle):
        dlgDetalle.setWindowTitle(QCoreApplication.translate("dlgDetalle", u"Detalle del producto", None))
        self.lblCategoriaTxt.setText(QCoreApplication.translate("dlgDetalle", u"Categor\u00eda:", None))
        self.lblPrecioTxt.setText(QCoreApplication.translate("dlgDetalle", u"Precio:", None))
        self.lblContenidoTitulo.setText(QCoreApplication.translate("dlgDetalle", u"Contenido:", None))
        self.btnCerrar.setText(QCoreApplication.translate("dlgDetalle", u"Cerrar", None))
    # retranslateUi

