import sys
from PySide6.QtWidgets import QApplication
from mainwidget import MainWidget

if __name__ == "__main__":
    app = QApplication([])
    window = MainWidget()
    window.show()
    sys.exit(app.exec())
