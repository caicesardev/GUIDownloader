# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'About.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QDialog, QHBoxLayout, QLabel,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

from src.widgets.hard_shadow import HardShadowButton
from src.widgets.outlined_label import OutlinedLabel
from src.widgets.svg_picture import SvgPicture
import images_rc

class Ui_About(object):
    def setupUi(self, About):
        if not About.objectName():
            About.setObjectName(u"About")
        About.resize(480, 460)
        icon = QIcon()
        icon.addFile(u":/res/images/logo.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        About.setWindowIcon(icon)
        self.about_layout = QVBoxLayout(About)
        self.about_layout.setSpacing(10)
        self.about_layout.setObjectName(u"about_layout")
        self.about_layout.setContentsMargins(28, 24, 28, 18)
        self.picture_logo = SvgPicture(About)
        self.picture_logo.setObjectName(u"picture_logo")
        self.picture_logo.setMinimumSize(QSize(128, 128))
        self.picture_logo.setMaximumSize(QSize(128, 128))
        self.picture_logo.setProperty(u"source", u":/res/images/logo.svg")

        self.about_layout.addWidget(self.picture_logo, 0, Qt.AlignmentFlag.AlignHCenter)

        self.lbl_window_title = OutlinedLabel(About)
        self.lbl_window_title.setObjectName(u"lbl_window_title")
        self.lbl_window_title.setText(u"GUIDownloader")
        self.lbl_window_title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.about_layout.addWidget(self.lbl_window_title)

        self.lbl_version = QLabel(About)
        self.lbl_version.setObjectName(u"lbl_version")
        self.lbl_version.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.about_layout.addWidget(self.lbl_version)

        self.lbl_description = QLabel(About)
        self.lbl_description.setObjectName(u"lbl_description")
        self.lbl_description.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_description.setWordWrap(True)

        self.about_layout.addWidget(self.lbl_description)

        self.lbl_repository = QLabel(About)
        self.lbl_repository.setObjectName(u"lbl_repository")
        self.lbl_repository.setText(u"<a href=\"https://github.com/caicesardev/GUIDownloader\">github.com/caicesardev/GUIDownloader</a>")
        self.lbl_repository.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_repository.setOpenExternalLinks(True)

        self.about_layout.addWidget(self.lbl_repository)

        self.lbl_components = QLabel(About)
        self.lbl_components.setObjectName(u"lbl_components")
        self.lbl_components.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_components.setProperty(u"muted", True)

        self.about_layout.addWidget(self.lbl_components)

        self.lbl_copyright = QLabel(About)
        self.lbl_copyright.setObjectName(u"lbl_copyright")
        self.lbl_copyright.setText(u"\u00a9 2022 Caio Gomes")
        self.lbl_copyright.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_copyright.setProperty(u"muted", True)

        self.about_layout.addWidget(self.lbl_copyright)

        self.about_spacer = QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.about_layout.addItem(self.about_spacer)

        self.about_buttons_layout = QHBoxLayout()
        self.about_buttons_layout.setObjectName(u"about_buttons_layout")
        self.btn_about_qt = HardShadowButton(About)
        self.btn_about_qt.setObjectName(u"btn_about_qt")
        self.btn_about_qt.setAutoDefault(False)

        self.about_buttons_layout.addWidget(self.btn_about_qt)

        self.btn_close = HardShadowButton(About)
        self.btn_close.setObjectName(u"btn_close")

        self.about_buttons_layout.addWidget(self.btn_close)


        self.about_layout.addLayout(self.about_buttons_layout)


        self.retranslateUi(About)
        self.btn_close.clicked.connect(About.reject)

        QMetaObject.connectSlotsByName(About)
    # setupUi

    def retranslateUi(self, About):
        About.setWindowTitle(QCoreApplication.translate("About", u"About GUIDownloader", None))
        self.lbl_description.setText(QCoreApplication.translate("About", u"Educational YouTube downloader built with Python, Qt and yt-dlp. Free software under the MIT license.", None))
        self.btn_about_qt.setText(QCoreApplication.translate("About", u"About Qt", None))
        self.btn_close.setText(QCoreApplication.translate("About", u"Close", None))
    # retranslateUi

