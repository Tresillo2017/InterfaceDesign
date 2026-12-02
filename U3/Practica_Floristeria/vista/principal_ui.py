# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'principal.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QHBoxLayout, QHeaderView,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QSpacerItem, QStatusBar, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(900, 600)
        MainWindow.setMinimumSize(QSize(760, 480))
        MainWindow.setStyleSheet(u"QMainWindow, QWidget#centralwidget { background-color: #F1F8F2; }\n"
"QPushButton#btnNuevoProducto { background-color: #20726A; color: white; font-weight: 600; border-radius: 6px; padding: 8px 16px; }\n"
"QPushButton#btnNuevoProducto:hover { background-color: #1A5C56; }\n"
"QLineEdit#txtBuscar { background-color: white; border: 1px solid #7BBFB8; border-radius: 6px; padding: 8px; color: #1E4D49; }\n"
"QTableWidget { background-color: #F1F8F2; gridline-color: #D5DDD7; border: none; }\n"
"QHeaderView::section { background-color: #F1F8F2; color: #1E4D49; font-weight: 600; border: 1px solid #D5DDD7; padding: 4px; }\n"
"QStatusBar { background-color: #255A58; color: white; }")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.layoutPrincipal = QVBoxLayout(self.centralwidget)
        self.layoutPrincipal.setObjectName(u"layoutPrincipal")
        self.layoutSuperior = QHBoxLayout()
        self.layoutSuperior.setObjectName(u"layoutSuperior")
        self.btnNuevoProducto = QPushButton(self.centralwidget)
        self.btnNuevoProducto.setObjectName(u"btnNuevoProducto")

        self.layoutSuperior.addWidget(self.btnNuevoProducto)

        self.espaciador = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layoutSuperior.addItem(self.espaciador)

        self.txtBuscar = QLineEdit(self.centralwidget)
        self.txtBuscar.setObjectName(u"txtBuscar")
        self.txtBuscar.setMinimumSize(QSize(320, 0))
        self.txtBuscar.setClearButtonEnabled(True)

        self.layoutSuperior.addWidget(self.txtBuscar)


        self.layoutPrincipal.addLayout(self.layoutSuperior)

        self.tablaProductos = QTableWidget(self.centralwidget)
        if (self.tablaProductos.columnCount() < 4):
            self.tablaProductos.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tablaProductos.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tablaProductos.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tablaProductos.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tablaProductos.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tablaProductos.setObjectName(u"tablaProductos")
        self.tablaProductos.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tablaProductos.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.tablaProductos.setColumnCount(4)

        self.layoutPrincipal.addWidget(self.tablaProductos)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"La alegr\u00eda de la huerta", None))
#if QT_CONFIG(tooltip)
        self.btnNuevoProducto.setToolTip(QCoreApplication.translate("MainWindow", u"Crear un nuevo producto", None))
#endif // QT_CONFIG(tooltip)
        self.btnNuevoProducto.setText(QCoreApplication.translate("MainWindow", u"\uff0b Nuevo producto", None))
        self.txtBuscar.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\U0001f50d Buscar producto...", None))
        ___qtablewidgetitem = self.tablaProductos.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"Imagen", None))
        ___qtablewidgetitem1 = self.tablaProductos.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"T\u00edtulo", None))
        ___qtablewidgetitem2 = self.tablaProductos.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Categor\u00eda", None))
        ___qtablewidgetitem3 = self.tablaProductos.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Acciones", None))
    # retranslateUi

