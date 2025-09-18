# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'supplier_card.ui'
##
## Created by: Qt User Interface Compiler version 6.8.1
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_supplierCard(object):
    def setupUi(self, supplierCard):
        if not supplierCard.objectName():
            supplierCard.setObjectName(u"supplierCard")
        supplierCard.resize(400, 125)
        supplierCard.setMinimumSize(QSize(0, 125))
        supplierCard.setMaximumSize(QSize(16777215, 125))
        self.verticalLayout = QVBoxLayout(supplierCard)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.cardLayout = QWidget(supplierCard)
        self.cardLayout.setObjectName(u"cardLayout")
        self.cardLayout.setStyleSheet(u"#cardLayout{\n"
"	border: 2px solid black;\n"
"	background: #ABCFCE;\n"
"}\n"
"\n"
"#cardLayout:hover{\n"
"	background: #546F94;\n"
"}")
        self.horizontalLayout = QHBoxLayout(self.cardLayout)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.name = QLabel(self.cardLayout)
        self.name.setObjectName(u"name")
        font = QFont()
        font.setFamilies([u"Comic Sans MS"])
        font.setPointSize(12)
        self.name.setFont(font)

        self.verticalLayout_2.addWidget(self.name)

        self.rate = QLabel(self.cardLayout)
        self.rate.setObjectName(u"rate")
        font1 = QFont()
        font1.setFamilies([u"Comic Sans MS"])
        self.rate.setFont(font1)

        self.verticalLayout_2.addWidget(self.rate)

        self.date = QLabel(self.cardLayout)
        self.date.setObjectName(u"date")
        self.date.setFont(font1)

        self.verticalLayout_2.addWidget(self.date)


        self.horizontalLayout.addLayout(self.verticalLayout_2)


        self.verticalLayout.addWidget(self.cardLayout)


        self.retranslateUi(supplierCard)

        QMetaObject.connectSlotsByName(supplierCard)
    # setupUi

    def retranslateUi(self, supplierCard):
        supplierCard.setWindowTitle(QCoreApplication.translate("supplierCard", u"Form", None))
        self.name.setText(QCoreApplication.translate("supplierCard", u"TextLabel", None))
        self.rate.setText(QCoreApplication.translate("supplierCard", u"TextLabel", None))
        self.date.setText(QCoreApplication.translate("supplierCard", u"TextLabel", None))
    # retranslateUi

