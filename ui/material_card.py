from PySide6.QtWidgets import QWidget, QMainWindow

from dbq.models import Material
from ui.edit_page import EditPage
from ui.ui_material_card import Ui_materialCard


class MaterialCard(QWidget, Ui_materialCard):
    def __init__(self, main_window: QMainWindow, material: Material):
        super().__init__()
        self.setupUi(self)
        self.main_window = main_window
        self.material = material
        self.title.setText(f"{material.type.name} | {material.name}")
        self.min_count.setText(f"Минимальное количество: {material.min_count} {material.unit}")
        self.count.setText(f"Количество на складе: {material.count} {material.unit}")
        self.cost.setText(f"Цена: {material.unit_cost} р / Единица измерения: {material.unit}")
        self.part_cost.setText(f"Стоимость партии: {material.part_cost(material.count, material.min_count, material.count_pack, material.unit_cost)}")

    def mousePressEvent(self, event):
        self.main_window.setCentralWidget(EditPage(self.main_window, self.material))

