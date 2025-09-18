# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'suppliers_page.ui'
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

class Ui_suppliersPage(object):
    def setupUi(self, suppliersPage):
        if not suppliersPage.objectName():
            suppliersPage.setObjectName(u"suppliersPage")
        suppliersPage.resize(400, 300)
        self.verticalLayout = QVBoxLayout(suppliersPage)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.suppliersLabel = QLabel(suppliersPage)
        self.suppliersLabel.setObjectName(u"suppliersLabel")
        font = QFont()
        font.setFamilies([u"Comic Sans MS"])
        font.setPointSize(12)
        self.suppliersLabel.setFont(font)

        self.verticalLayout.addWidget(self.suppliersLabel, 0, Qt.AlignmentFlag.AlignHCenter)

        self.backButton = QPushButton(suppliersPage)
        self.backButton.setObjectName(u"backButton")
        font1 = QFont()
        font1.setFamilies([u"Comic Sans MS"])
        self.backButton.setFont(font1)

        self.verticalLayout.addWidget(self.backButton)

        self.scrollArea = QScrollArea(suppliersPage)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.suppliersAreaLayout = QWidget()
        self.suppliersAreaLayout.setObjectName(u"suppliersAreaLayout")
        self.suppliersAreaLayout.setGeometry(QRect(0, 0, 380, 18))
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.suppliersAreaLayout.sizePolicy().hasHeightForWidth())
        self.suppliersAreaLayout.setSizePolicy(sizePolicy)
        self.verticalLayout_2 = QVBoxLayout(self.suppliersAreaLayout)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.scrollArea.setWidget(self.suppliersAreaLayout)

        self.verticalLayout.addWidget(self.scrollArea)


        self.retranslateUi(suppliersPage)

        QMetaObject.connectSlotsByName(suppliersPage)
    # setupUi

    def retranslateUi(self, suppliersPage):
        suppliersPage.setWindowTitle(QCoreApplication.translate("suppliersPage", u"Form", None))
        self.suppliersLabel.setText(QCoreApplication.translate("suppliersPage", u"\u041f\u043e\u0441\u0442\u0430\u0432\u0449\u0438\u043a\u0438", None))
        self.backButton.setText(QCoreApplication.translate("suppliersPage", u"\u041d\u0430\u0437\u0430\u0434", None))
    # retranslateUi

