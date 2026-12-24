from pathlib import Path

from PySide6.QtWidgets import QDialog, QFileDialog, QLineEdit, QWidget

from src.models.session_browser import SessionBrowser
from src.settings.preferences import Preferences
from ui.Settings_ui import Ui_Settings


class SettingsWindow(QDialog, Ui_Settings):
    def __init__(self, preferences: Preferences, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setupUi(self)
        self._preferences = preferences
        self.path_edit.setText(str(preferences.download_directory))
        self.ffmpeg_path_edit.setText(preferences.ffmpeg_location)
        self._show_session_browsers()
        self._connect_signals()

    def _show_session_browsers(self) -> None:
        for browser in SessionBrowser:
            self.combo_session_browser.addItem(browser.label, browser)
        self.combo_session_browser.setCurrentText(self._preferences.session_browser.label)

    def _connect_signals(self) -> None:
        self.open_btn.clicked.connect(lambda: self._choose_directory(self.path_edit))
        self.open_ffmpeg_path.clicked.connect(lambda: self._choose_directory(self.ffmpeg_path_edit))
        self.path_edit.textChanged.connect(self._save_download_directory)
        self.ffmpeg_path_edit.textChanged.connect(self._save_ffmpeg_location)
        self.combo_session_browser.currentIndexChanged.connect(self._save_session_browser)

    def _choose_directory(self, target: QLineEdit) -> None:
        directory = QFileDialog.getExistingDirectory(self, "Seleccionar carpeta", target.text())
        if directory:
            target.setText(str(Path(directory)))

    def _save_download_directory(self, directory: str) -> None:
        self._preferences.download_directory = Path(directory)

    def _save_ffmpeg_location(self, location: str) -> None:
        self._preferences.ffmpeg_location = location

    def _save_session_browser(self) -> None:
        self._preferences.session_browser = self.combo_session_browser.currentData()
