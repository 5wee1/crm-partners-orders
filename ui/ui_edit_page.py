# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'edit_page.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QLabel, QLineEdit,
    QPushButton, QScrollArea, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_edit_page(object):
    def setupUi(self, edit_page):
        if not edit_page.objectName():
            edit_page.setObjectName(u"edit_page")
        edit_page.resize(400, 502)
        self.verticalLayout = QVBoxLayout(edit_page)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.scrollArea = QScrollArea(edit_page)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 380, 452))
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.scrollAreaWidgetContents.sizePolicy().hasHeightForWidth())
        self.scrollAreaWidgetContents.setSizePolicy(sizePolicy)
        self.verticalLayout_2 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label = QLabel(self.scrollAreaWidgetContents)
        self.label.setObjectName(u"label")

        self.verticalLayout_2.addWidget(self.label)

        self.nameField = QLineEdit(self.scrollAreaWidgetContents)
        self.nameField.setObjectName(u"nameField")

        self.verticalLayout_2.addWidget(self.nameField)

        self.label_2 = QLabel(self.scrollAreaWidgetContents)
        self.label_2.setObjectName(u"label_2")

        self.verticalLayout_2.addWidget(self.label_2)

        self.typeField = QComboBox(self.scrollAreaWidgetContents)
        self.typeField.setObjectName(u"typeField")

        self.verticalLayout_2.addWidget(self.typeField)

        self.label_3 = QLabel(self.scrollAreaWidgetContents)
        self.label_3.setObjectName(u"label_3")

        self.verticalLayout_2.addWidget(self.label_3)

        self.countField = QLineEdit(self.scrollAreaWidgetContents)
        self.countField.setObjectName(u"countField")

        self.verticalLayout_2.addWidget(self.countField)

        self.label_4 = QLabel(self.scrollAreaWidgetContents)
        self.label_4.setObjectName(u"label_4")

        self.verticalLayout_2.addWidget(self.label_4)

        self.unitField = QLineEdit(self.scrollAreaWidgetContents)
        self.unitField.setObjectName(u"unitField")

        self.verticalLayout_2.addWidget(self.unitField)

        self.label_5 = QLabel(self.scrollAreaWidgetContents)
        self.label_5.setObjectName(u"label_5")

        self.verticalLayout_2.addWidget(self.label_5)

        self.countPackField = QLineEdit(self.scrollAreaWidgetContents)
        self.countPackField.setObjectName(u"countPackField")

        self.verticalLayout_2.addWidget(self.countPackField)

        self.label_6 = QLabel(self.scrollAreaWidgetContents)
        self.label_6.setObjectName(u"label_6")

        self.verticalLayout_2.addWidget(self.label_6)

        self.minCountField = QLineEdit(self.scrollAreaWidgetContents)
        self.minCountField.setObjectName(u"minCountField")

        self.verticalLayout_2.addWidget(self.minCountField)

        self.label_7 = QLabel(self.scrollAreaWidgetContents)
        self.label_7.setObjectName(u"label_7")

        self.verticalLayout_2.addWidget(self.label_7)

        self.unitCostField = QLineEdit(self.scrollAreaWidgetContents)
        self.unitCostField.setObjectName(u"unitCostField")

        self.verticalLayout_2.addWidget(self.unitCostField)

        self.editButton = QPushButton(self.scrollAreaWidgetContents)
        self.editButton.setObjectName(u"editButton")

        self.verticalLayout_2.addWidget(self.editButton)

        self.supplierButton = QPushButton(self.scrollAreaWidgetContents)
        self.supplierButton.setObjectName(u"supplierButton")

        self.verticalLayout_2.addWidget(self.supplierButton)

        self.cancelButton = QPushButton(self.scrollAreaWidgetContents)
        self.cancelButton.setObjectName(u"cancelButton")

        self.verticalLayout_2.addWidget(self.cancelButton)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout.addWidget(self.scrollArea)


        self.retranslateUi(edit_page)

        QMetaObject.connectSlotsByName(edit_page)
    # setupUi

    def retranslateUi(self, edit_page):
        edit_page.setWindowTitle(QCoreApplication.translate("edit_page", u"Form", None))
        self.label.setText(QCoreApplication.translate("edit_page", u"\u041d\u0430\u0438\u043c\u0435\u043d\u043e\u0432\u0430\u043d\u0438\u0435:", None))
        self.label_2.setText(QCoreApplication.translate("edit_page", u"\u0422\u0438\u043f \u043c\u0430\u0442\u0435\u0440\u0438\u0430\u043b\u0430:", None))
        self.label_3.setText(QCoreApplication.translate("edit_page", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u043d\u0430 \u0441\u043a\u043b\u0430\u0434\u0435:", None))
        self.label_4.setText(QCoreApplication.translate("edit_page", u"\u0415\u0434\u0438\u043d\u0438\u0446\u0430 \u0438\u0437\u043c\u0435\u0440\u0435\u043d\u0438\u044f:", None))
        self.label_5.setText(QCoreApplication.translate("edit_page", u"\u041a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e \u0432 \u0443\u043f\u0430\u043a\u043e\u0432\u043a\u0435:", None))
        self.label_6.setText(QCoreApplication.translate("edit_page", u"\u041c\u0438\u043d\u0438\u043c\u0430\u043b\u044c\u043d\u043e\u0435 \u043a\u043e\u043b\u0438\u0447\u0435\u0441\u0442\u0432\u043e:", None))
        self.label_7.setText(QCoreApplication.translate("edit_page", u"\u0426\u0435\u043d\u0430 \u0435\u0434\u0438\u043d\u0438\u0446\u044b \u043c\u0430\u0442\u0435\u0440\u0438\u0430\u043b\u0430:", None))
        self.editButton.setText(QCoreApplication.translate("edit_page", u"\u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c", None))
        self.supplierButton.setText(QCoreApplication.translate("edit_page", u"\u041f\u043e\u0441\u0442\u0430\u0432\u0449\u0438\u043a\u0438", None))
        self.cancelButton.setText(QCoreApplication.translate("edit_page", u"\u041e\u0442\u043c\u0435\u043d\u0430", None))
    # retranslateUi

