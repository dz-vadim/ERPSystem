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
        settings_page_button.clicked.connect(self.open_settings_page)
        settings_page_button_widget = DrawerButton(settings_page_button, "⚙️ Settings", "⚙️")

        warehouse_page_button = QPushButton("🏣 Warehouse")
        warehouse_page_button.setObjectName("warehouse-button")
        warehouse_page_button.clicked.connect(self.open_warehouse_page)
        warehouse_page_button_widget = DrawerButton(warehouse_page_button, "🏣 Warehouse", "🏣")

        jobs_page_button = QPushButton("📋 Jobs")
        jobs_page_button.setObjectName("jobs-button")
        jobs_page_button.clicked.connect(self.open_jobs_page)
        jobs_page_button_widget = DrawerButton(jobs_page_button, "📋 Jobs", "📋")

        quit_page_button = QPushButton("🚪 Quit")
        quit_page_button.setObjectName("quit-button")
        quit_page_button.clicked.connect(self.quit_app)
        quit_page_button_widget = DrawerButton(quit_page_button, "🚪 Quit", "🚪")

        self.drawer.init_layout(home_page_button_widget,
                                warehouse_page_button_widget,
                                jobs_page_button_widget,
                                settings_page_button_widget,
                                quit_page_button_widget)

    def open_home_page(self) -> None:
        pass

    def open_warehouse_page(self) -> None:
        pass

    def open_jobs_page(self) -> None:
        pass

    def open_settings_page(self) -> None:
        pass

    def quit_app(self) -> None:
        pass

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = BusinessERP()
    window.show()
    sys.exit(app.exec_())