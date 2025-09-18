from operator import countOf

from PySide6.QtWidgets import QWidget, QMainWindow, QMessageBox
from openpyxl.cell.cell import get_type

from dbq.models import Material
from ui.ui_add_page import Ui_add_page
from ui.validator import Validator


class AddPage(QWidget, Ui_add_page):
    def __init__(self, main_window: QMainWindow):
        super().__init__()
        self.setupUi(self)
        self.main_window = main_window
        self.types = {
            1: "Пластичные материалы",
            2: "Добавка",
            3: "Электролит",
            4: "Глазурь",
            5: "Пигмент"
        }
        self.typeField.addItems(self.types.values())
        self.addButton.clicked.connect(self.add)
        self.cancelButton.clicked.connect(self.cancel)

    def get_type_id(self) -> int:
        return list(self.types.keys())[self.typeField.currentIndex()]

    def add(self):
        name = self.nameField.text().strip()
        count = self.countField.text().strip()
        unit = self.unitField.text().strip()
        count_pack = self.countPackField.text().strip()
        min_count = self.minCountField.text().strip()
        unit_cost = self.unitCostField.text().strip()

        error = Validator.validate(name, count, unit, count_pack, min_count, unit_cost)

        if error:
            QMessageBox.warning(self, "Ошибка", error, QMessageBox.StandardButton.Ok, QMessageBox.StandardButton.Ok)
        else:
            if QMessageBox.question(self, "Добавление", "Добавить мателиал?", QMessageBox.StandardButton.Ok,
                                    QMessageBox.StandardButton.Cancel) == QMessageBox.StandardButton.Ok:
                material = Material(
                    name=name,
                    type_id=self.get_type_id(),
                    count=count,
                    unit=unit,
                    count_pack=count_pack,
                    min_count=min_count,
                    unit_cost=unit_cost
                )
                material.save()
                self.cancel()


    def cancel(self):
        from ui.materials_page import MaterialsPage
        self.main_window.setCentralWidget(MaterialsPage(self.main_window))