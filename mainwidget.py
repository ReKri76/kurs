from PySide6.QtWidgets import QWidget
from ui_window import Ui_MainWindow

from Utils import *

class MainWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

    