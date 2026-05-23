from PyQt5.QtWidgets import (QWidget,
                             QApplication,
                             QVBoxLayout,
                             QPushButton,
                             QLabel, )
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt, QPropertyAnimation
import sys
from basewindow import BaseWindow

class JobsWindow(BaseWindow):
    def __init__(self):
        super().__init__("Jobs window")
        layout = QVBoxLayout()
        self.setMinimumSize(0,0)
        layout.addWidget(QLabel("Jobs"))
        self.setLayout(layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = JobsWindow()
    window.show()
    sys.exit(app.exec_())