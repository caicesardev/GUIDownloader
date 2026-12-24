import sys

from PySide6.QtWidgets import QApplication

from constants import APP_NAME, VERSION
from src.services.appearance import initialize_appearance
from src.settings.preferences import Preferences
from src.windows.main_window import MainWindow


def main() -> None:
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setApplicationVersion(VERSION)
    preferences = Preferences()
    initialize_appearance(app, preferences.language, preferences.theme)

    window = MainWindow(preferences)
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
