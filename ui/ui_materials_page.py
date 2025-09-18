# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'materials_page.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QPushButton, QScrollArea,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_materialsPage(object):
    def setupUi(self, materialsPage):
        if not materialsPage.objectName():
            materialsPage.setObjectName(u"materialsPage")
        materialsPage.resize(400, 300)
        self.verticalLayout = QVBoxLayout(materialsPage)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.photo = QLabel(materialsPage)
        self.photo.setObjectName(u"photo")
        self.photo.setMinimumSize(QSize(100, 100))
        self.photo.setMaximumSize(QSize(100, 100))
        font = QFont()
        font.setFamilies([u"Yu Gothic UI"])
        self.photo.setFont(font)
        self.photo.setPixmap(QPixmap(u"../resources/\u041c\u043e\u0437\u0430\u0438\u043a\u0430.png"))
        self.photo.setScaledContents(True)

        self.verticalLayout.addWidget(self.photo, 0, Qt.AlignmentFlag.AlignHCenter)

        self.label = QLabel(materialsPage)
        self.label.setObjectName(u"label")
        font1 = QFont()
        font1.setFamilies([u"Comic Sans MS"])
        font1.setPointSize(12)
        self.label.setFont(font1)

        self.verticalLayout.addWidget(self.label, 0, Qt.AlignmentFlag.AlignHCenter)

        self.addButton = QPushButton(materialsPage)
        self.addButton.setObjectName(u"addButton")
        font2 = QFont()
        font2.setFamilies([u"Comic Sans MS"])
        self.addButton.setFont(font2)

        self.verticalLayout.addWidget(self.addButton)

        self.scrollArea = QScrollArea(materialsPage)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.materialsAreaLayout = QWidget()
        self.materialsAreaLayout.setObjectName(u"materialsAreaLayout")
        self.materialsAreaLayout.setGeometry(QRect(0, 0, 380, 18))
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.materialsAreaLayout.sizePolicy().hasHeightForWidth())
        self.materialsAreaLayout.setSizePolicy(sizePolicy)
        self.verticalLayout_2 = QVBoxLayout(self.materialsAreaLayout)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.scrollArea.setWidget(self.materialsAreaLayout)

        self.verticalLayout.addWidget(self.scrollArea)


        self.retranslateUi(materialsPage)

        QMetaObject.connectSlotsByName(materialsPage)
    # setupUi

    def retranslateUi(self, materialsPage):
        materialsPage.setWindowTitle(QCoreApplication.translate("materialsPage", u"Form", None))
        self.photo.setText("")
        self.label.setText(QCoreApplication.translate("materialsPage", u"\u0421\u043f\u0438\u0441\u043e\u043a \u043c\u0430\u0442\u0435\u0440\u0438\u0430\u043b\u043e\u0432", None))
        self.addButton.setText(QCoreApplication.translate("materialsPage", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u043c\u0430\u0442\u0435\u0440\u0438\u0430\u043b", None))
    # retranslateUi

