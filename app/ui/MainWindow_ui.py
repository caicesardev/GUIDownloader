# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MainWindow.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QSizePolicy, QSpacerItem,
    QStackedWidget, QVBoxLayout, QWidget)

from src.widgets.cat_progress_bar import CatProgressBar
from src.widgets.hard_shadow import (HardShadowButton, HardShadowCard)
from src.widgets.outlined_label import OutlinedLabel
from src.widgets.svg_picture import SvgPicture
import images_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(740, 700)
        MainWindow.setMinimumSize(QSize(660, 600))
        MainWindow.setAcceptDrops(True)
        MainWindow.setWindowTitle(u"GUIDownloader")
        icon = QIcon()
        icon.addFile(u":/res/images/logo.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        MainWindow.setWindowIcon(icon)
        self.central_widget = QWidget(MainWindow)
        self.central_widget.setObjectName(u"central_widget")
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setSpacing(18)
        self.main_layout.setObjectName(u"main_layout")
        self.main_layout.setContentsMargins(24, 20, 24, 20)
        self.header_layout = QHBoxLayout()
        self.header_layout.setSpacing(8)
        self.header_layout.setObjectName(u"header_layout")
        self.lbl_app_name = OutlinedLabel(self.central_widget)
        self.lbl_app_name.setObjectName(u"lbl_app_name")
        self.lbl_app_name.setText(u"GUIDownloader")

        self.header_layout.addWidget(self.lbl_app_name)

        self.header_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.header_layout.addItem(self.header_spacer)

        self.btn_settings = HardShadowButton(self.central_widget)
        self.btn_settings.setObjectName(u"btn_settings")
#if QT_CONFIG(shortcut)
        self.btn_settings.setShortcut(u"Ctrl+,")
#endif // QT_CONFIG(shortcut)

        self.header_layout.addWidget(self.btn_settings)

        self.btn_about = HardShadowButton(self.central_widget)
        self.btn_about.setObjectName(u"btn_about")

        self.header_layout.addWidget(self.btn_about)


        self.main_layout.addLayout(self.header_layout)

        self.content_card = HardShadowCard(self.central_widget)
        self.content_card.setObjectName(u"content_card")
        self.content_layout = QVBoxLayout(self.content_card)
        self.content_layout.setSpacing(12)
        self.content_layout.setObjectName(u"content_layout")
        self.content_layout.setContentsMargins(20, 24, 20, 18)
        self.url_layout = QHBoxLayout()
        self.url_layout.setSpacing(8)
        self.url_layout.setObjectName(u"url_layout")
        self.url_input = QLineEdit(self.content_card)
        self.url_input.setObjectName(u"url_input")
        self.url_input.setMinimumSize(QSize(0, 40))
        self.url_input.setClearButtonEnabled(True)

        self.url_layout.addWidget(self.url_input)

        self.btn_paste = HardShadowButton(self.content_card)
        self.btn_paste.setObjectName(u"btn_paste")
        self.btn_paste.setMinimumSize(QSize(90, 40))

        self.url_layout.addWidget(self.btn_paste)


        self.content_layout.addLayout(self.url_layout)

        self.lbl_url_error = QLabel(self.content_card)
        self.lbl_url_error.setObjectName(u"lbl_url_error")
        self.lbl_url_error.setVisible(False)

        self.content_layout.addWidget(self.lbl_url_error)

        self.page_stack = QStackedWidget(self.content_card)
        self.page_stack.setObjectName(u"page_stack")
        self.empty_card = QFrame()
        self.empty_card.setObjectName(u"empty_card")
        self.empty_layout = QVBoxLayout(self.empty_card)
        self.empty_layout.setSpacing(8)
        self.empty_layout.setObjectName(u"empty_layout")
        self.empty_top_spacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.empty_layout.addItem(self.empty_top_spacer)

        self.picture_empty = SvgPicture(self.empty_card)
        self.picture_empty.setObjectName(u"picture_empty")
        self.picture_empty.setMinimumSize(QSize(240, 146))
        self.picture_empty.setMaximumSize(QSize(240, 146))
        self.picture_empty.setProperty(u"source", u":/res/images/cats/asleep.svg")

        self.empty_layout.addWidget(self.picture_empty, 0, Qt.AlignmentFlag.AlignHCenter)

        self.lbl_empty_title = QLabel(self.empty_card)
        self.lbl_empty_title.setObjectName(u"lbl_empty_title")
        self.lbl_empty_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_empty_title.setWordWrap(True)

        self.empty_layout.addWidget(self.lbl_empty_title)

        self.lbl_empty_text = QLabel(self.empty_card)
        self.lbl_empty_text.setObjectName(u"lbl_empty_text")
        self.lbl_empty_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_empty_text.setWordWrap(True)
        self.lbl_empty_text.setProperty(u"muted", True)

        self.empty_layout.addWidget(self.lbl_empty_text)

        self.empty_bottom_spacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.empty_layout.addItem(self.empty_bottom_spacer)

        self.page_stack.addWidget(self.empty_card)
        self.loading_card = QFrame()
        self.loading_card.setObjectName(u"loading_card")
        self.loading_layout = QVBoxLayout(self.loading_card)
        self.loading_layout.setSpacing(16)
        self.loading_layout.setObjectName(u"loading_layout")
        self.loading_layout.setContentsMargins(40, -1, 40, -1)
        self.loading_top_spacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.loading_layout.addItem(self.loading_top_spacer)

        self.lbl_loading = QLabel(self.loading_card)
        self.lbl_loading.setObjectName(u"lbl_loading")
        self.lbl_loading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_loading.setWordWrap(True)

        self.loading_layout.addWidget(self.lbl_loading)

        self.loading_bar = CatProgressBar(self.loading_card)
        self.loading_bar.setObjectName(u"loading_bar")
        self.loading_bar.setMaximum(0)
        self.loading_bar.setTextVisible(False)

        self.loading_layout.addWidget(self.loading_bar)

        self.loading_bottom_spacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.loading_layout.addItem(self.loading_bottom_spacer)

        self.page_stack.addWidget(self.loading_card)
        self.failure_card = QFrame()
        self.failure_card.setObjectName(u"failure_card")
        self.failure_layout = QVBoxLayout(self.failure_card)
        self.failure_layout.setSpacing(12)
        self.failure_layout.setObjectName(u"failure_layout")
        self.failure_layout.setContentsMargins(40, -1, 40, -1)
        self.failure_top_spacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.failure_layout.addItem(self.failure_top_spacer)

        self.picture_failure = SvgPicture(self.failure_card)
        self.picture_failure.setObjectName(u"picture_failure")
        self.picture_failure.setMinimumSize(QSize(134, 120))
        self.picture_failure.setMaximumSize(QSize(134, 120))
        self.picture_failure.setProperty(u"source", u":/res/images/cats/failure.svg")

        self.failure_layout.addWidget(self.picture_failure, 0, Qt.AlignmentFlag.AlignHCenter)

        self.lbl_failure_title = QLabel(self.failure_card)
        self.lbl_failure_title.setObjectName(u"lbl_failure_title")
        self.lbl_failure_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_failure_title.setWordWrap(True)

        self.failure_layout.addWidget(self.lbl_failure_title)

        self.lbl_failure_text = QLabel(self.failure_card)
        self.lbl_failure_text.setObjectName(u"lbl_failure_text")
        self.lbl_failure_text.setText(u"")
        self.lbl_failure_text.setTextFormat(Qt.TextFormat.PlainText)
        self.lbl_failure_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_failure_text.setWordWrap(True)
        self.lbl_failure_text.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)

        self.failure_layout.addWidget(self.lbl_failure_text)

        self.failure_buttons_layout = QHBoxLayout()
        self.failure_buttons_layout.setObjectName(u"failure_buttons_layout")
        self.failure_left_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.failure_buttons_layout.addItem(self.failure_left_spacer)

        self.btn_failure_settings = HardShadowButton(self.failure_card)
        self.btn_failure_settings.setObjectName(u"btn_failure_settings")
        self.btn_failure_settings.setMinimumSize(QSize(0, 38))

        self.failure_buttons_layout.addWidget(self.btn_failure_settings)

        self.btn_retry = HardShadowButton(self.failure_card)
        self.btn_retry.setObjectName(u"btn_retry")
        self.btn_retry.setMinimumSize(QSize(0, 38))
        self.btn_retry.setProperty(u"primary", True)

        self.failure_buttons_layout.addWidget(self.btn_retry)

        self.failure_right_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.failure_buttons_layout.addItem(self.failure_right_spacer)


        self.failure_layout.addLayout(self.failure_buttons_layout)

        self.failure_bottom_spacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.failure_layout.addItem(self.failure_bottom_spacer)

        self.page_stack.addWidget(self.failure_card)

        self.content_layout.addWidget(self.page_stack)


        self.main_layout.addWidget(self.content_card)

        MainWindow.setCentralWidget(self.central_widget)

        self.retranslateUi(MainWindow)

        self.page_stack.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
#if QT_CONFIG(tooltip)
        self.btn_settings.setToolTip(QCoreApplication.translate("MainWindow", u"Settings (Ctrl+,)", None))
#endif // QT_CONFIG(tooltip)
        self.btn_settings.setText(QCoreApplication.translate("MainWindow", u"Settings", None))
        self.btn_about.setText(QCoreApplication.translate("MainWindow", u"About", None))
#if QT_CONFIG(accessibility)
        self.url_input.setAccessibleName(QCoreApplication.translate("MainWindow", u"YouTube link", None))
#endif // QT_CONFIG(accessibility)
        self.url_input.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Paste a YouTube link\u2026", None))
#if QT_CONFIG(tooltip)
        self.btn_paste.setToolTip(QCoreApplication.translate("MainWindow", u"Paste the link from the clipboard and look up its formats", None))
#endif // QT_CONFIG(tooltip)
        self.btn_paste.setText(QCoreApplication.translate("MainWindow", u"Paste", None))
        self.lbl_url_error.setText(QCoreApplication.translate("MainWindow", u"This is not a YouTube link.", None))
        self.lbl_empty_title.setText(QCoreApplication.translate("MainWindow", u"Paste a link to get started", None))
        self.lbl_empty_text.setText(QCoreApplication.translate("MainWindow", u"You can also drag a YouTube link here. The available formats will appear automatically.", None))
        self.lbl_loading.setText(QCoreApplication.translate("MainWindow", u"Looking up the available formats\u2026", None))
        self.lbl_failure_title.setText(QCoreApplication.translate("MainWindow", u"The video could not be loaded", None))
        self.btn_failure_settings.setText(QCoreApplication.translate("MainWindow", u"Open settings", None))
        self.btn_retry.setText(QCoreApplication.translate("MainWindow", u"Try again", None))
        pass
    # retranslateUi

