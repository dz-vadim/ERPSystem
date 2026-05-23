import sys
from dataclasses import dataclass
from PyQt5.QtWidgets import (QHBoxLayout,
                             QApplication,
                             QVBoxLayout,
                             QLabel,
                             QPushButton, QWidget)
from basewindow import BaseWindow, Drawer

class BusinessERP(BaseWindow):
    def __init__(self) -> None:
        super().__init__("Robocode ERP", 600, 400)
        main_layout = QHBoxLayout()
        drawer_layout = QVBoxLayout()
        content_layout = QVBoxLayout()
        content_layout.addWidget(QLabel("Main block"))

        self.drawer = Drawer()
        self.init_drawer()
        drawer_layout.addWidget(self.drawer.widget)

        main_layout.addLayout(drawer_layout)
        main_layout.addLayout(content_layout)
        self.setLayout(main_layout)

    def init_drawer(self) -> None:
        @dataclass
        class DrawerButton:
            widget: QPushButton
            open_icon: str
            close_icon: str

        home_page_button = QPushButton("🏠 Home")
        home_page_button.setObjectName("drawer-button")
        home_page_button.clicked.connect(self.open_home_page)
        home_page_button_widget = DrawerButton(home_page_button, "🏠 Home", "🏠")

        settings_page_button = QPushButton("⚙️ Settings")
        settings_page_button.setObjectName("settings-button")
        settings_page_button.clicked.connect(self.open_home_page)
        settings_page_button_widget = DrawerButton(settings_page_button, "⚙️ Settings", "⚙️")

        self.drawer.init_layout(home_page_button_widget,
                                settings_page_button_widget)

    def open_home_page(self) -> None:
        pass

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = BusinessERP()
    window.show()
    sys.exit(app.exec_())