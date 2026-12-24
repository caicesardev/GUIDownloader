from collections.abc import Iterable
from enum import Enum
from pathlib import Path

from PySide6.QtCore import QEvent, QSignalBlocker
from PySide6.QtWidgets import QApplication, QComboBox, QDialog, QFileDialog, QLineEdit, QWidget

from src.models.language import Language
from src.models.session_browser import SessionBrowser
from src.models.theme import Theme
from src.services.appearance import apply_language, apply_theme
from src.settings.preferences import Preferences
from ui.Settings_ui import Ui_Settings


class SettingsWindow(QDialog, Ui_Settings):
    def __init__(self, preferences: Preferences, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setupUi(self)
        self._preferences = preferences
        self.destination_edit.setText(str(preferences.download_directory))
        self.ffmpeg_edit.setText(preferences.ffmpeg_location)
        self._show_choices()
        self._connect_signals()

    def _show_choices(self) -> None:
        self._fill_combo(self.combo_language, Language, self._preferences.language)
        self._fill_combo(self.combo_theme, Theme, self._preferences.theme)
        self._fill_combo(self.combo_session_browser, SessionBrowser.available(), self._preferences.session_browser)

    @staticmethod
    def _fill_combo(combo: QComboBox, choices: Iterable[Enum], selected: Enum) -> None:
        with QSignalBlocker(combo):
            combo.clear()
            for index, choice in enumerate(choices):
                combo.addItem(choice.label, choice)
                if choice is selected:
                    combo.setCurrentIndex(index)

    def _connect_signals(self) -> None:
        self.combo_language.currentIndexChanged.connect(self._save_language)
        self.combo_theme.currentIndexChanged.connect(self._save_theme)
        self.combo_session_browser.currentIndexChanged.connect(self._save_session_browser)
        self.btn_change_destination.clicked.connect(lambda: self._choose_directory(self.destination_edit))
        self.btn_change_ffmpeg.clicked.connect(lambda: self._choose_directory(self.ffmpeg_edit))
        self.destination_edit.textChanged.connect(self._save_download_directory)
        self.ffmpeg_edit.textChanged.connect(self._save_ffmpeg_location)

    def _choose_directory(self, target: QLineEdit) -> None:
        directory = QFileDialog.getExistingDirectory(self, self.tr("Choose a folder"), target.text())
        if directory:
            target.setText(str(Path(directory)))

    def _save_language(self) -> None:
        self._preferences.language = self.combo_language.currentData()
        apply_language(QApplication.instance(), self._preferences.language)

    def _save_theme(self) -> None:
        self._preferences.theme = self.combo_theme.currentData()
        apply_theme(QApplication.instance(), self._preferences.theme)

    def _save_session_browser(self) -> None:
        self._preferences.session_browser = self.combo_session_browser.currentData()

    def _save_download_directory(self, directory: str) -> None:
        self._preferences.download_directory = Path(directory)

    def _save_ffmpeg_location(self, location: str) -> None:
        self._preferences.ffmpeg_location = location

    def changeEvent(self, event: QEvent) -> None:
        if event.type() == QEvent.Type.LanguageChange:
            self.retranslateUi(self)
            self._show_choices()
        super().changeEvent(event)
