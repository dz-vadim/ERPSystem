from PyQt5.QtWidgets import (QWidget,
                             QApplication,
                             QVBoxLayout,
                             QPushButton,
                             QLabel, )
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt, QPropertyAnimation
import sys
from basewindow import BaseWindow

class WarehouseWindow(BaseWindow):
    def __init__(self):
        super().__init__("Warehouse window")
        layout = QVBoxLayout()
        self.setMinimumSize(0,0)
        layout.addWidget(QLabel("Warehouse"))
        self.setLayout(layout)
#2530917
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = WarehouseWindow()
    window.show()
    sys.exit(app.exec_())