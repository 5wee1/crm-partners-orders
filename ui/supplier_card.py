from PySide6.QtWidgets import QWidget

from dbq.models import Supplier
from ui.ui_supplier_card import Ui_supplierCard


class SupplierCard(QWidget, Ui_supplierCard):
    def __init__(self, supplier: Supplier):
        super().__init__()
        self.setupUi(self)
        self.supplier = supplier
        self.name.setText(f"{supplier.name}")
        self.rate.setText(f"Рейтинг: {supplier.rate}")
        self.date.setText(f"Дата начала работы: {supplier.date_start_work}")