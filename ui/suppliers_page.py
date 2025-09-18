from PySide6.QtWidgets import QMainWindow, QWidget

from dbq.models import Material
from ui.edit_page import EditPage
from ui.supplier_card import SupplierCard
from ui.ui_suppliers_page import Ui_suppliersPage


class SuppliersPage(QWidget, Ui_suppliersPage):
    def __init__(self, main_window: QMainWindow, material: Material):
        super().__init__()
        self.setupUi(self)
        self.main_window = main_window
        self.material = material
        self.suppliersLabel.setText(f"Поставщики {material.name}")
        self.backButton.clicked.connect(self.back)
        suppliers = self.material.suppliers
        suppliers_area = self.suppliersAreaLayout.layout()
        for supplier in suppliers:
            suppliers_area.addWidget(SupplierCard(supplier))

    def back(self):
        self.main_window.setCentralWidget(EditPage(self.main_window, self.material))
