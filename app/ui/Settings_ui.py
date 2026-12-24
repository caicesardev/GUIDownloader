# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Settings.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QFormLayout,
    QHBoxLayout, QLabel, QLineEdit, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

from src.widgets.hard_shadow import (HardShadowButton, HardShadowGroupBox)
from src.widgets.outlined_label import OutlinedLabel
import images_rc

class Ui_Settings(object):
    def setupUi(self, Settings):
        if not Settings.objectName():
            Settings.setObjectName(u"Settings")
        Settings.resize(720, 690)
        Settings.setMinimumSize(QSize(720, 690))
        icon = QIcon()
        icon.addFile(u":/res/images/logo.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        Settings.setWindowIcon(icon)
        self.settings_layout = QVBoxLayout(Settings)
        self.settings_layout.setSpacing(14)
        self.settings_layout.setObjectName(u"settings_layout")
        self.settings_layout.setContentsMargins(24, 18, 24, 18)
        self.lbl_window_title = OutlinedLabel(Settings)
        self.lbl_window_title.setObjectName(u"lbl_window_title")

        self.settings_layout.addWidget(self.lbl_window_title)

        self.lbl_settings_description = QLabel(Settings)
        self.lbl_settings_description.setObjectName(u"lbl_settings_description")

        self.settings_layout.addWidget(self.lbl_settings_description)

        self.group_appearance = HardShadowGroupBox(Settings)
        self.group_appearance.setObjectName(u"group_appearance")
        self.group_appearance_layout = QFormLayout(self.group_appearance)
        self.group_appearance_layout.setObjectName(u"group_appearance_layout")
        self.group_appearance_layout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
        self.group_appearance_layout.setLabelAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.group_appearance_layout.setHorizontalSpacing(16)
        self.group_appearance_layout.setVerticalSpacing(10)
        self.lbl_language = QLabel(self.group_appearance)
        self.lbl_language.setObjectName(u"lbl_language")

        self.group_appearance_layout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lbl_language)

        self.combo_language = QComboBox(self.group_appearance)
        self.combo_language.setObjectName(u"combo_language")
        self.combo_language.setMinimumSize(QSize(0, 34))

        self.group_appearance_layout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.combo_language)

        self.lbl_theme = QLabel(self.group_appearance)
        self.lbl_theme.setObjectName(u"lbl_theme")

        self.group_appearance_layout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lbl_theme)

        self.combo_theme = QComboBox(self.group_appearance)
        self.combo_theme.setObjectName(u"combo_theme")
        self.combo_theme.setMinimumSize(QSize(0, 34))

        self.group_appearance_layout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.combo_theme)


        self.settings_layout.addWidget(self.group_appearance)

        self.group_downloads = HardShadowGroupBox(Settings)
        self.group_downloads.setObjectName(u"group_downloads")
        self.group_downloads_layout = QFormLayout(self.group_downloads)
        self.group_downloads_layout.setObjectName(u"group_downloads_layout")
        self.group_downloads_layout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
        self.group_downloads_layout.setLabelAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.group_downloads_layout.setHorizontalSpacing(16)
        self.group_downloads_layout.setVerticalSpacing(10)
        self.lbl_destination = QLabel(self.group_downloads)
        self.lbl_destination.setObjectName(u"lbl_destination")

        self.group_downloads_layout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lbl_destination)

        self.destination_edit_layout = QHBoxLayout()
        self.destination_edit_layout.setSpacing(8)
        self.destination_edit_layout.setObjectName(u"destination_edit_layout")
        self.destination_edit = QLineEdit(self.group_downloads)
        self.destination_edit.setObjectName(u"destination_edit")
        self.destination_edit.setMinimumSize(QSize(0, 38))
        self.destination_edit.setReadOnly(True)

        self.destination_edit_layout.addWidget(self.destination_edit)

        self.btn_change_destination = HardShadowButton(self.group_downloads)
        self.btn_change_destination.setObjectName(u"btn_change_destination")
        self.btn_change_destination.setMinimumSize(QSize(90, 38))
        self.btn_change_destination.setAutoDefault(False)

        self.destination_edit_layout.addWidget(self.btn_change_destination)


        self.group_downloads_layout.setLayout(0, QFormLayout.ItemRole.FieldRole, self.destination_edit_layout)

        self.lbl_ffmpeg = QLabel(self.group_downloads)
        self.lbl_ffmpeg.setObjectName(u"lbl_ffmpeg")

        self.group_downloads_layout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lbl_ffmpeg)

        self.ffmpeg_edit_layout = QHBoxLayout()
        self.ffmpeg_edit_layout.setSpacing(8)
        self.ffmpeg_edit_layout.setObjectName(u"ffmpeg_edit_layout")
        self.ffmpeg_edit = QLineEdit(self.group_downloads)
        self.ffmpeg_edit.setObjectName(u"ffmpeg_edit")
        self.ffmpeg_edit.setMinimumSize(QSize(0, 38))
        self.ffmpeg_edit.setClearButtonEnabled(True)

        self.ffmpeg_edit_layout.addWidget(self.ffmpeg_edit)

        self.btn_change_ffmpeg = HardShadowButton(self.group_downloads)
        self.btn_change_ffmpeg.setObjectName(u"btn_change_ffmpeg")
        self.btn_change_ffmpeg.setMinimumSize(QSize(90, 38))
        self.btn_change_ffmpeg.setAutoDefault(False)

        self.ffmpeg_edit_layout.addWidget(self.btn_change_ffmpeg)


        self.group_downloads_layout.setLayout(1, QFormLayout.ItemRole.FieldRole, self.ffmpeg_edit_layout)


        self.settings_layout.addWidget(self.group_downloads)

        self.group_session = HardShadowGroupBox(Settings)
        self.group_session.setObjectName(u"group_session")
        self.group_session_layout = QFormLayout(self.group_session)
        self.group_session_layout.setObjectName(u"group_session_layout")
        self.group_session_layout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
        self.group_session_layout.setLabelAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.group_session_layout.setHorizontalSpacing(16)
        self.group_session_layout.setVerticalSpacing(10)
        self.lbl_session_browser = QLabel(self.group_session)
        self.lbl_session_browser.setObjectName(u"lbl_session_browser")

        self.group_session_layout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lbl_session_browser)

        self.combo_session_browser = QComboBox(self.group_session)
        self.combo_session_browser.setObjectName(u"combo_session_browser")
        self.combo_session_browser.setMinimumSize(QSize(0, 34))

        self.group_session_layout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.combo_session_browser)

        self.lbl_session_warning = QLabel(self.group_session)
        self.lbl_session_warning.setObjectName(u"lbl_session_warning")
        self.lbl_session_warning.setWordWrap(True)
        self.lbl_session_warning.setProperty(u"muted", True)

        self.group_session_layout.setWidget(1, QFormLayout.ItemRole.SpanningRole, self.lbl_session_warning)


        self.settings_layout.addWidget(self.group_session)

        self.settings_spacer = QSpacerItem(20, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.settings_layout.addItem(self.settings_spacer)

        self.btn_close = HardShadowButton(Settings)
        self.btn_close.setObjectName(u"btn_close")

        self.settings_layout.addWidget(self.btn_close, 0, Qt.AlignmentFlag.AlignRight)


        self.retranslateUi(Settings)
        self.btn_close.clicked.connect(Settings.reject)

        QMetaObject.connectSlotsByName(Settings)
    # setupUi

    def retranslateUi(self, Settings):
        Settings.setWindowTitle(QCoreApplication.translate("Settings", u"Settings", None))
        self.lbl_window_title.setText(QCoreApplication.translate("Settings", u"Settings", None))
        self.lbl_settings_description.setText(QCoreApplication.translate("Settings", u"Changes are saved and applied automatically.", None))
        self.group_appearance.setTitle(QCoreApplication.translate("Settings", u"Appearance", None))
        self.lbl_language.setText(QCoreApplication.translate("Settings", u"Language", None))
#if QT_CONFIG(accessibility)
        self.combo_language.setAccessibleName(QCoreApplication.translate("Settings", u"Language", None))
#endif // QT_CONFIG(accessibility)
        self.lbl_theme.setText(QCoreApplication.translate("Settings", u"Theme", None))
#if QT_CONFIG(accessibility)
        self.combo_theme.setAccessibleName(QCoreApplication.translate("Settings", u"Theme", None))
#endif // QT_CONFIG(accessibility)
        self.group_downloads.setTitle(QCoreApplication.translate("Settings", u"Downloads", None))
        self.lbl_destination.setText(QCoreApplication.translate("Settings", u"Folder", None))
#if QT_CONFIG(tooltip)
        self.destination_edit.setToolTip(QCoreApplication.translate("Settings", u"Folder where downloads are saved", None))
#endif // QT_CONFIG(tooltip)
        self.btn_change_destination.setText(QCoreApplication.translate("Settings", u"Change\u2026", None))
        self.lbl_ffmpeg.setText(QCoreApplication.translate("Settings", u"FFmpeg", None))
#if QT_CONFIG(tooltip)
        self.ffmpeg_edit.setToolTip(QCoreApplication.translate("Settings", u"Folder that contains FFmpeg. Leave it empty to use the included one.", None))
#endif // QT_CONFIG(tooltip)
        self.ffmpeg_edit.setPlaceholderText(QCoreApplication.translate("Settings", u"Automatic (FFmpeg included)", None))
        self.btn_change_ffmpeg.setText(QCoreApplication.translate("Settings", u"Change\u2026", None))
        self.group_session.setTitle(QCoreApplication.translate("Settings", u"YouTube session", None))
        self.lbl_session_browser.setText(QCoreApplication.translate("Settings", u"Browser", None))
#if QT_CONFIG(accessibility)
        self.combo_session_browser.setAccessibleName(QCoreApplication.translate("Settings", u"Browser", None))
#endif // QT_CONFIG(accessibility)
        self.lbl_session_warning.setText(QCoreApplication.translate("Settings", u"Turn it on only if YouTube asks you to confirm that you are not a bot. Firefox is the most reliable; close any other browser completely first. The app will read the cookies of that browser, and YouTube might restrict your account.", None))
        self.btn_close.setText(QCoreApplication.translate("Settings", u"Close", None))
    # retranslateUi

