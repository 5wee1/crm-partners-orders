from PySide6 import QtGui
from PySide6.QtWidgets import QWidget, QMainWindow

from dbq.models import Material
from ui.add_page import AddPage
from ui.material_card import MaterialCard
from ui.ui_materials_page import Ui_materialsPage


class MaterialsPage(QWidget, Ui_materialsPage):
    def __init__(self, main_window: QMainWindow):
        super().__init__()
        self.setupUi(self)
        self.main_window = main_window
        pixmap = QtGui.QPixmap("resources/Мозаика.png")
        self.photo.setPixmap(pixmap)
        self.addButton.clicked.connect(self.add_material)
        materials = Material.get_all()
        materials_area = self.materialsAreaLayout.layout()
        for material in materials:
            materials_area.addWidget(MaterialCard(self.main_window, material))


    def add_material(self):
        self.main_window.setCentralWidget(AddPage(self.main_window))