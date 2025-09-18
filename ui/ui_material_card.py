# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'material_card.ui'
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

class Ui_materialCard(object):
    def setupUi(self, materialCard):
        if not materialCard.objectName():
            materialCard.setObjectName(u"materialCard")
        materialCard.resize(400, 125)
        materialCard.setMinimumSize(QSize(0, 125))
        materialCard.setMaximumSize(QSize(16777215, 125))
        self.verticalLayout = QVBoxLayout(materialCard)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.cardLayout = QWidget(materialCard)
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
        self.title = QLabel(self.cardLayout)
        self.title.setObjectName(u"title")
        font = QFont()
        font.setFamilies([u"Comic Sans MS"])
        font.setPointSize(12)
        self.title.setFont(font)

        self.verticalLayout_2.addWidget(self.title)

        self.min_count = QLabel(self.cardLayout)
        self.min_count.setObjectName(u"min_count")
        font1 = QFont()
        font1.setFamilies([u"Comic Sans MS"])
        self.min_count.setFont(font1)

        self.verticalLayout_2.addWidget(self.min_count)

        self.count = QLabel(self.cardLayout)
        self.count.setObjectName(u"count")
        self.count.setFont(font1)

        self.verticalLayout_2.addWidget(self.count)

        self.cost = QLabel(self.cardLayout)
        self.cost.setObjectName(u"cost")
        self.cost.setFont(font1)

        self.verticalLayout_2.addWidget(self.cost)


        self.horizontalLayout.addLayout(self.verticalLayout_2)

        self.part_cost = QLabel(self.cardLayout)
        self.part_cost.setObjectName(u"part_cost")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.part_cost.sizePolicy().hasHeightForWidth())
        self.part_cost.setSizePolicy(sizePolicy)
        self.part_cost.setFont(font)

        self.horizontalLayout.addWidget(self.part_cost)


        self.verticalLayout.addWidget(self.cardLayout)


        self.retranslateUi(materialCard)

        QMetaObject.connectSlotsByName(materialCard)
    # setupUi

    def retranslateUi(self, materialCard):
        materialCard.setWindowTitle(QCoreApplication.translate("materialCard", u"Form", None))
        self.title.setText(QCoreApplication.translate("materialCard", u"TextLabel", None))
        self.min_count.setText(QCoreApplication.translate("materialCard", u"TextLabel", None))
        self.count.setText(QCoreApplication.translate("materialCard", u"TextLabel", None))
        self.cost.setText(QCoreApplication.translate("materialCard", u"TextLabel", None))
        self.part_cost.setText(QCoreApplication.translate("materialCard", u"TextLabel", None))
    # retranslateUi

