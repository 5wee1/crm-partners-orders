import sys

from PySide6 import QtWidgets
from PySide6.QtGui import QIcon

from ui.main_window import MainWindow
from ui.materials_page import MaterialsPage


def run_app():
    app = QtWidgets.QApplication(sys.argv)
    app.setWindowIcon(QIcon('resources/Мозаика.ico'))
    app.setStyle("windowsvista")

    main_window = MainWindow()
    main_window.setCentralWidget(MaterialsPage(main_window))
    main_window.show()

    sys.exit(app.exec())

