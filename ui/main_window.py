from PySide6.QtWidgets import QMainWindow


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setMinimumSize(500, 600)
        self.resize(800, 700)
        self.setWindowTitle('Мозайка')
