import unittest

from support import WindowTestCase

from PySide6.QtCore import QPoint
from PySide6.QtGui import QColor
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QWidget

from src.models.theme import Theme
from src.services.appearance import apply_theme
from src.widgets.cat_progress_bar import CatProgressBar
from src.widgets.hard_shadow import HardShadowButton
from src.widgets.outlined_label import OutlinedLabel
from src.widgets.peeking_cat import PeekingCat
from src.windows.stylesheet import LIGHT_COLORS

EAR_COLOR = QColor("#ff9ec7")
ANIMATION_TIMEOUT_MS = 2000
POLL_INTERVAL_MS = 50


class CatProgressBarTest(WindowTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.bar = CatProgressBar()
        self.bar.setMaximum(100)
        self.bar.setValue(0)
        self.bar.resize(600, 104)
        self.addCleanup(self.bar.deleteLater)

    def wait_until_shown(self, value: int) -> bool:
        for _ in range(ANIMATION_TIMEOUT_MS // POLL_INTERVAL_MS):
            if self.bar._shown_value == value:
                return True
            QTest.qWait(POLL_INTERVAL_MS)
        return False

    def head_position(self) -> int:
        image = self.bar.grab().toImage()
        ear_row = round(image.height() * 0.2)
        return max(x for x in range(image.width()) if image.pixelColor(x, ear_row) == EAR_COLOR)

    def test_cat_stretches_with_the_progress(self) -> None:
        self.bar.setValue(10)
        self.assertTrue(self.wait_until_shown(10))
        start = self.head_position()
        self.bar.setValue(80)
        self.assertTrue(self.wait_until_shown(80))
        self.assertGreater(self.head_position(), start + 200)

    def test_going_back_is_immediate(self) -> None:
        self.bar.setValue(90)
        self.assertTrue(self.wait_until_shown(90))
        self.bar.setValue(5)
        self.assertEqual(self.bar._shown_value, 5)

    def test_unknown_progress_still_draws_the_cat(self) -> None:
        self.bar.setMaximum(0)
        self.bar.show()
        QTest.qWait(700)
        self.assertGreater(self.head_position(), 0)


class PeekingCatTest(WindowTestCase):
    def test_looks_towards_the_target(self) -> None:
        parent = QWidget()
        self.addCleanup(parent.deleteLater)
        cat = PeekingCat(parent)
        center = cat.mapToGlobal(cat.rect().center())
        self.assertEqual(cat._gaze_towards(center + QPoint(500, 0)).x(), 1)
        self.assertEqual(cat._gaze_towards(center - QPoint(500, 0)).x(), -1)
        self.assertTrue(cat._gaze_towards(center).isNull())


class HardShadowButtonTest(WindowTestCase):
    def test_takes_the_shadow_color_of_the_theme(self) -> None:
        apply_theme(self.app, Theme.LIGHT)
        button = HardShadowButton()
        self.addCleanup(button.deleteLater)
        button.ensurePolished()
        self.assertEqual(button.shadowColor, QColor(LIGHT_COLORS["line"]))


class OutlinedLabelTest(WindowTestCase):
    def test_reserves_space_for_its_text(self) -> None:
        label = OutlinedLabel()
        self.addCleanup(label.deleteLater)
        label.setText("GUI")
        short_width = label.sizeHint().width()
        label.setText("GUIDownloader")
        self.assertGreater(label.sizeHint().width(), short_width)


if __name__ == "__main__":
    unittest.main()
