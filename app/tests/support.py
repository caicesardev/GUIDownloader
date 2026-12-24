import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtCore import QSettings
from PySide6.QtWidgets import QApplication

from src.models.language import Language
from src.models.theme import Theme
from src.services.appearance import apply_language, apply_theme
from src.settings.preferences import Preferences


class WindowTestCase(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.settings = QSettings(str(Path(directory.name) / "preferences.ini"), QSettings.Format.IniFormat)
        self.addCleanup(self.settings.sync)
        settings_patch = patch("src.settings.preferences.QSettings", return_value=self.settings)
        settings_patch.start()
        self.addCleanup(settings_patch.stop)
        self.preferences = Preferences()
        self.app = QApplication.instance() or QApplication([])
        apply_language(self.app, Language.ENGLISH)
        self.addCleanup(apply_theme, self.app, Theme.SYSTEM)
        self.addCleanup(apply_language, self.app, Language.ENGLISH)
