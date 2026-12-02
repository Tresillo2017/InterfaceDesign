# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formulario.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QHBoxLayout,
    QLabel, QLineEdit, QPlainTextEdit, QPushButton,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_dlgFormulario(object):
    def setupUi(self, dlgFormulario):
        if not dlgFormulario.objectName():
            dlgFormulario.setObjectName(u"dlgFormulario")
        dlgFormulario.resize(900, 560)
        dlgFormulario.setMinimumSize(QSize(720, 480))
        dlgFormulario.setStyleSheet(u"QDialog { background-color: #F1F8F2; }\n"
"QLabel { color: #14806F; font-weight: 700; font-size: 14px; }\n"
"QLineEdit, QComboBox, QPlainTextEdit { background-color: white; color: #1E3B38; border: 1px solid #20726A; border-radius: 5px; padding: 6px; }\n"
"QPushButton { background-color: #20726A; color: white; font-weight: 600; border-radius: 6px; padding: 8px; }\n"
"QPushButton:hover { background-color: #1A5C56; }")
        self.layoutRaiz = QVBoxLayout(dlgFormulario)
        self.layoutRaiz.setObjectName(u"layoutRaiz")
        self.layoutCampos = QHBoxLayout()
        self.layoutCampos.setObjectName(u"layoutCampos")
        self.layoutIzquierda = QVBoxLayout()
        self.layoutIzquierda.setObjectName(u"layoutIzquierda")
        self.lblTitulo = QLabel(dlgFormulario)
        self.lblTitulo.setObjectName(u"lblTitulo")

        self.layoutIzquierda.addWidget(self.lblTitulo)

        self.txtTitulo = QLineEdit(dlgFormulario)
        self.txtTitulo.setObjectName(u"txtTitulo")
        self.txtTitulo.setMaxLength(150)

        self.layoutIzquierda.addWidget(self.txtTitulo)

        self.lblCategoria = QLabel(dlgFormulario)
        self.lblCategoria.setObjectName(u"lblCategoria")

        self.layoutIzquierda.addWidget(self.lblCategoria)

        self.cmbCategoria = QComboBox(dlgFormulario)
        self.cmbCategoria.setObjectName(u"cmbCategoria")

        self.layoutIzquierda.addWidget(self.cmbCategoria)

        self.lblPrecio = QLabel(dlgFormulario)
        self.lblPrecio.setObjectName(u"lblPrecio")

        self.layoutIzquierda.addWidget(self.lblPrecio)

        self.txtPrecio = QLineEdit(dlgFormulario)
        self.txtPrecio.setObjectName(u"txtPrecio")

        self.layoutIzquierda.addWidget(self.txtPrecio)

        self.lblImagen = QLabel(dlgFormulario)
        self.lblImagen.setObjectName(u"lblImagen")

        self.layoutIzquierda.addWidget(self.lblImagen)

        self.layoutImagen = QHBoxLayout()
        self.layoutImagen.setObjectName(u"layoutImagen")
        self.txtImagen = QLineEdit(dlgFormulario)
        self.txtImagen.setObjectName(u"txtImagen")
        self.txtImagen.setReadOnly(True)

        self.layoutImagen.addWidget(self.txtImagen)

        self.btnSelImagen = QPushButton(dlgFormulario)
        self.btnSelImagen.setObjectName(u"btnSelImagen")

        self.layoutImagen.addWidget(self.btnSelImagen)


        self.layoutIzquierda.addLayout(self.layoutImagen)


        self.layoutCampos.addLayout(self.layoutIzquierda)

        self.layoutDerecha = QVBoxLayout()
        self.layoutDerecha.setObjectName(u"layoutDerecha")
        self.lblContenido = QLabel(dlgFormulario)
        self.lblContenido.setObjectName(u"lblContenido")

        self.layoutDerecha.addWidget(self.lblContenido)

        self.txtContenido = QPlainTextEdit(dlgFormulario)
        self.txtContenido.setObjectName(u"txtContenido")

        self.layoutDerecha.addWidget(self.txtContenido)


        self.layoutCampos.addLayout(self.layoutDerecha)


        self.layoutRaiz.addLayout(self.layoutCampos)

        self.layoutBotones = QHBoxLayout()
        self.layoutBotones.setObjectName(u"layoutBotones")
        self.btnGuardar = QPushButton(dlgFormulario)
        self.btnGuardar.setObjectName(u"btnGuardar")

        self.layoutBotones.addWidget(self.btnGuardar)

        self.btnCancelar = QPushButton(dlgFormulario)
        self.btnCancelar.setObjectName(u"btnCancelar")

        self.layoutBotones.addWidget(self.btnCancelar)


        self.layoutRaiz.addLayout(self.layoutBotones)


        self.retranslateUi(dlgFormulario)

        QMetaObject.connectSlotsByName(dlgFormulario)
    # setupUi

    def retranslateUi(self, dlgFormulario):
        dlgFormulario.setWindowTitle(QCoreApplication.translate("dlgFormulario", u"Nuevo producto", None))
        self.lblTitulo.setText(QCoreApplication.translate("dlgFormulario", u"T\u00edtulo:", None))
        self.lblCategoria.setText(QCoreApplication.translate("dlgFormulario", u"Categor\u00eda:", None))
        self.lblPrecio.setText(QCoreApplication.translate("dlgFormulario", u"Precio (\u20ac):", None))
        self.lblImagen.setText(QCoreApplication.translate("dlgFormulario", u"Imagen:", None))
#if QT_CONFIG(tooltip)
        self.btnSelImagen.setToolTip(QCoreApplication.translate("dlgFormulario", u"Elegir una imagen JPG o PNG", None))
#endif // QT_CONFIG(tooltip)
        self.btnSelImagen.setText(QCoreApplication.translate("dlgFormulario", u"\U0001f4c2", None))
        self.lblContenido.setText(QCoreApplication.translate("dlgFormulario", u"Contenido:", None))
        self.btnGuardar.setText(QCoreApplication.translate("dlgFormulario", u"Crear producto", None))
        self.btnCancelar.setText(QCoreApplication.translate("dlgFormulario", u"Cancelar", None))
    # retranslateUi

