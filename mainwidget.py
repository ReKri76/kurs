from PySide6.QtWidgets import QWidget
from ui_window import Ui_MainWindow

from Utils import *

class MainWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.__sorted_array = None
        self.__reversed_array = None
        self.__unsorted_array = None
        self.__partially_sorted_array = None
        self.__max_value = self.ui.spinMaxElement.value()
        self.__size = self.ui.spinArraySize.value()
        self.ui.compare_button.clicked.connect(self.compare)
        self.ui.selectionGroup.setExclusive(True)
        for button in self.ui.selectionGroup.buttons():
            button.setCheckable(True)

    def compare(self):
        chosen_button = self.ui.selectionGroup.checkedButton()

