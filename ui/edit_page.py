from PySide6.QtWidgets import QWidget, QMainWindow, QMessageBox

from dbq.models import Material
from ui.ui_edit_page import Ui_edit_page
from ui.validator import Validator


class EditPage(QWidget, Ui_edit_page):
    def __init__(self, main_window: QMainWindow, material: Material):
        super().__init__()
        self.setupUi(self)
        self.main_window = main_window
        self.material = material
        self.nameField.setText(self.material.name)
        self.types = {
            1: "Пластичные материалы",
            2: "Добавка",
            3: "Электролит",
            4: "Глазурь",
            5: "Пигмент"
        }
        self.typeField.addItems(self.types.values())
        current_type_name = self.types.get(self.material.type_id, "Пластичные материалы")
        self.typeField.setCurrentText(current_type_name)
        self.countField.setText(str(self.material.count))
        self.unitField.setText(self.material.unit)
        self.countPackField.setText(str(self.material.count_pack))
        self.minCountField.setText(str(self.material.min_count))
        self.unitCostField.setText(str(self.material.unit_cost))
        self.editButton.clicked.connect(self.edit)
        self.supplierButton.clicked.connect(self.supplier)
        self.cancelButton.clicked.connect(self.cancel)

    def get_type_id(self) -> int:
        return list(self.types.keys())[self.typeField.currentIndex()]

    def edit(self):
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
            if QMessageBox.question(self, "Редактирование", "Редактировать мателиал?", QMessageBox.StandardButton.Ok,
                                    QMessageBox.StandardButton.Cancel) == QMessageBox.StandardButton.Ok:
                self.material.name = name
                self.material.type_id = self.get_type_id()
                self.material.count = count
                self.material.unit = unit
                self.material.count_pack = count_pack
                self.material.min_count = min_count
                self.unitCostField.setText(unit_cost)
                self.material.save()
                self.cancel()


    def cancel(self):
        from ui.materials_page import MaterialsPage
        self.main_window.setCentralWidget(MaterialsPage(self.main_window))

    def supplier(self):
        from ui.suppliers_page import SuppliersPage
        self.main_window.setCentralWidget(SuppliersPage(self.main_window, self.material))