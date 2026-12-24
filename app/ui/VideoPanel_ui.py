# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'VideoPanel.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QHBoxLayout,
    QLabel, QLineEdit, QSizePolicy, QSpacerItem,
    QTabWidget, QVBoxLayout, QWidget)

from src.widgets.cat_progress_bar import CatProgressBar
from src.widgets.hard_shadow import HardShadowButton
from src.widgets.svg_picture import SvgPicture

class Ui_VideoPanel(object):
    def setupUi(self, VideoPanel):
        if not VideoPanel.objectName():
            VideoPanel.setObjectName(u"VideoPanel")
        VideoPanel.resize(672, 500)
        self.panel_layout = QVBoxLayout(VideoPanel)
        self.panel_layout.setSpacing(12)
        self.panel_layout.setObjectName(u"panel_layout")
        self.panel_layout.setContentsMargins(0, 0, 0, 0)
        self.video_card = QFrame(VideoPanel)
        self.video_card.setObjectName(u"video_card")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.video_card.sizePolicy().hasHeightForWidth())
        self.video_card.setSizePolicy(sizePolicy)
        self.card_layout = QHBoxLayout(self.video_card)
        self.card_layout.setSpacing(16)
        self.card_layout.setObjectName(u"card_layout")
        self.card_layout.setContentsMargins(0, 0, 0, 0)
        self.lbl_thumbnail = QLabel(self.video_card)
        self.lbl_thumbnail.setObjectName(u"lbl_thumbnail")
        self.lbl_thumbnail.setMinimumSize(QSize(182, 105))
        self.lbl_thumbnail.setMaximumSize(QSize(182, 105))

        self.card_layout.addWidget(self.lbl_thumbnail)

        self.details_layout = QVBoxLayout()
        self.details_layout.setSpacing(6)
        self.details_layout.setObjectName(u"details_layout")
        self.lbl_title = QLabel(self.video_card)
        self.lbl_title.setObjectName(u"lbl_title")
        self.lbl_title.setTextFormat(Qt.TextFormat.PlainText)
        self.lbl_title.setWordWrap(True)
        self.lbl_title.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)

        self.details_layout.addWidget(self.lbl_title)

        self.lbl_details = QLabel(self.video_card)
        self.lbl_details.setObjectName(u"lbl_details")
        self.lbl_details.setTextFormat(Qt.TextFormat.PlainText)
        self.lbl_details.setProperty(u"muted", True)

        self.details_layout.addWidget(self.lbl_details)

        self.details_spacer = QSpacerItem(20, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.details_layout.addItem(self.details_spacer)


        self.card_layout.addLayout(self.details_layout)


        self.panel_layout.addWidget(self.video_card)

        self.options_panel = QWidget(VideoPanel)
        self.options_panel.setObjectName(u"options_panel")
        self.options_panel_layout = QVBoxLayout(self.options_panel)
        self.options_panel_layout.setSpacing(10)
        self.options_panel_layout.setObjectName(u"options_panel_layout")
        self.options_panel_layout.setContentsMargins(0, 0, 0, 0)
        self.tab_widget = QTabWidget(self.options_panel)
        self.tab_widget.setObjectName(u"tab_widget")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.tab_widget.sizePolicy().hasHeightForWidth())
        self.tab_widget.setSizePolicy(sizePolicy1)
        self.video_tab = QWidget()
        self.video_tab.setObjectName(u"video_tab")
        self.video_options_layout = QHBoxLayout(self.video_tab)
        self.video_options_layout.setSpacing(10)
        self.video_options_layout.setObjectName(u"video_options_layout")
        self.video_options_layout.setContentsMargins(0, 10, 4, 2)
        self.lbl_video_quality = QLabel(self.video_tab)
        self.lbl_video_quality.setObjectName(u"lbl_video_quality")

        self.video_options_layout.addWidget(self.lbl_video_quality)

        self.combo_video_quality = QComboBox(self.video_tab)
        self.combo_video_quality.setObjectName(u"combo_video_quality")
        self.combo_video_quality.setEnabled(False)
        self.combo_video_quality.setMinimumSize(QSize(0, 34))

        self.video_options_layout.addWidget(self.combo_video_quality)

        self.lbl_video_format = QLabel(self.video_tab)
        self.lbl_video_format.setObjectName(u"lbl_video_format")

        self.video_options_layout.addWidget(self.lbl_video_format)

        self.combo_video_format = QComboBox(self.video_tab)
        self.combo_video_format.setObjectName(u"combo_video_format")
        self.combo_video_format.setEnabled(False)
        self.combo_video_format.setMinimumSize(QSize(110, 34))
        self.combo_video_format.setMaximumSize(QSize(110, 16777215))

        self.video_options_layout.addWidget(self.combo_video_format)

        self.video_options_layout.setStretch(1, 1)
        self.tab_widget.addTab(self.video_tab, "")
        self.audio_tab = QWidget()
        self.audio_tab.setObjectName(u"audio_tab")
        self.audio_options_layout = QHBoxLayout(self.audio_tab)
        self.audio_options_layout.setSpacing(10)
        self.audio_options_layout.setObjectName(u"audio_options_layout")
        self.audio_options_layout.setContentsMargins(0, 10, 4, 2)
        self.lbl_audio_quality = QLabel(self.audio_tab)
        self.lbl_audio_quality.setObjectName(u"lbl_audio_quality")

        self.audio_options_layout.addWidget(self.lbl_audio_quality)

        self.combo_audio_quality = QComboBox(self.audio_tab)
        self.combo_audio_quality.setObjectName(u"combo_audio_quality")
        self.combo_audio_quality.setEnabled(False)
        self.combo_audio_quality.setMinimumSize(QSize(0, 34))

        self.audio_options_layout.addWidget(self.combo_audio_quality)

        self.lbl_audio_format = QLabel(self.audio_tab)
        self.lbl_audio_format.setObjectName(u"lbl_audio_format")

        self.audio_options_layout.addWidget(self.lbl_audio_format)

        self.combo_audio_format = QComboBox(self.audio_tab)
        self.combo_audio_format.setObjectName(u"combo_audio_format")
        self.combo_audio_format.setEnabled(False)
        self.combo_audio_format.setMinimumSize(QSize(170, 34))
        self.combo_audio_format.setMaximumSize(QSize(170, 16777215))

        self.audio_options_layout.addWidget(self.combo_audio_format)

        self.audio_options_layout.setStretch(1, 1)
        self.tab_widget.addTab(self.audio_tab, "")

        self.options_panel_layout.addWidget(self.tab_widget)

        self.destination_layout = QHBoxLayout()
        self.destination_layout.setSpacing(8)
        self.destination_layout.setObjectName(u"destination_layout")
        self.lbl_destination = QLabel(self.options_panel)
        self.lbl_destination.setObjectName(u"lbl_destination")

        self.destination_layout.addWidget(self.lbl_destination)

        self.destination_edit = QLineEdit(self.options_panel)
        self.destination_edit.setObjectName(u"destination_edit")
        self.destination_edit.setMinimumSize(QSize(0, 38))
        self.destination_edit.setReadOnly(True)

        self.destination_layout.addWidget(self.destination_edit)

        self.btn_change_destination = HardShadowButton(self.options_panel)
        self.btn_change_destination.setObjectName(u"btn_change_destination")
        self.btn_change_destination.setMinimumSize(QSize(90, 38))

        self.destination_layout.addWidget(self.btn_change_destination)


        self.options_panel_layout.addLayout(self.destination_layout)


        self.panel_layout.addWidget(self.options_panel)

        self.panel_spacer = QSpacerItem(20, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.panel_layout.addItem(self.panel_spacer)

        self.outcome_frame = QFrame(VideoPanel)
        self.outcome_frame.setObjectName(u"outcome_frame")
        self.outcome_layout = QHBoxLayout(self.outcome_frame)
        self.outcome_layout.setSpacing(8)
        self.outcome_layout.setObjectName(u"outcome_layout")
        self.outcome_layout.setContentsMargins(12, 10, 12, 10)
        self.picture_outcome = SvgPicture(self.outcome_frame)
        self.picture_outcome.setObjectName(u"picture_outcome")
        self.picture_outcome.setMinimumSize(QSize(56, 50))
        self.picture_outcome.setMaximumSize(QSize(56, 50))
        self.picture_outcome.setProperty(u"source", u":/res/images/cats/done.svg")

        self.outcome_layout.addWidget(self.picture_outcome)

        self.outcome_texts_layout = QVBoxLayout()
        self.outcome_texts_layout.setSpacing(2)
        self.outcome_texts_layout.setObjectName(u"outcome_texts_layout")
        self.lbl_outcome_title = QLabel(self.outcome_frame)
        self.lbl_outcome_title.setObjectName(u"lbl_outcome_title")

        self.outcome_texts_layout.addWidget(self.lbl_outcome_title)

        self.lbl_outcome_text = QLabel(self.outcome_frame)
        self.lbl_outcome_text.setObjectName(u"lbl_outcome_text")
        self.lbl_outcome_text.setTextFormat(Qt.TextFormat.PlainText)
        self.lbl_outcome_text.setWordWrap(True)
        self.lbl_outcome_text.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)

        self.outcome_texts_layout.addWidget(self.lbl_outcome_text)


        self.outcome_layout.addLayout(self.outcome_texts_layout)

        self.btn_open_file = HardShadowButton(self.outcome_frame)
        self.btn_open_file.setObjectName(u"btn_open_file")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.btn_open_file.sizePolicy().hasHeightForWidth())
        self.btn_open_file.setSizePolicy(sizePolicy2)

        self.outcome_layout.addWidget(self.btn_open_file)

        self.btn_open_folder = HardShadowButton(self.outcome_frame)
        self.btn_open_folder.setObjectName(u"btn_open_folder")
        sizePolicy2.setHeightForWidth(self.btn_open_folder.sizePolicy().hasHeightForWidth())
        self.btn_open_folder.setSizePolicy(sizePolicy2)

        self.outcome_layout.addWidget(self.btn_open_folder)

        self.btn_outcome_settings = HardShadowButton(self.outcome_frame)
        self.btn_outcome_settings.setObjectName(u"btn_outcome_settings")
        sizePolicy2.setHeightForWidth(self.btn_outcome_settings.sizePolicy().hasHeightForWidth())
        self.btn_outcome_settings.setSizePolicy(sizePolicy2)

        self.outcome_layout.addWidget(self.btn_outcome_settings)


        self.panel_layout.addWidget(self.outcome_frame)

        self.progress_panel = QWidget(VideoPanel)
        self.progress_panel.setObjectName(u"progress_panel")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(1)
        sizePolicy3.setHeightForWidth(self.progress_panel.sizePolicy().hasHeightForWidth())
        self.progress_panel.setSizePolicy(sizePolicy3)
        self.progress_panel_layout = QVBoxLayout(self.progress_panel)
        self.progress_panel_layout.setSpacing(10)
        self.progress_panel_layout.setObjectName(u"progress_panel_layout")
        self.progress_panel_layout.setContentsMargins(0, 0, 0, 0)
        self.spacer_above_progress = QSpacerItem(20, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.progress_panel_layout.addItem(self.spacer_above_progress)

        self.lbl_progress = QLabel(self.progress_panel)
        self.lbl_progress.setObjectName(u"lbl_progress")
        self.lbl_progress.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.progress_panel_layout.addWidget(self.lbl_progress)

        self.progress_bar = CatProgressBar(self.progress_panel)
        self.progress_bar.setObjectName(u"progress_bar")
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(False)

        self.progress_panel_layout.addWidget(self.progress_bar)

        self.spacer_below_progress = QSpacerItem(20, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.progress_panel_layout.addItem(self.spacer_below_progress)


        self.panel_layout.addWidget(self.progress_panel)

        self.btn_download = HardShadowButton(VideoPanel)
        self.btn_download.setObjectName(u"btn_download")
        self.btn_download.setEnabled(False)
        self.btn_download.setMinimumSize(QSize(0, 58))
        self.btn_download.setText(u"")
        self.btn_download.setProperty(u"primary", True)

        self.panel_layout.addWidget(self.btn_download)

#if QT_CONFIG(shortcut)
        self.lbl_video_quality.setBuddy(self.combo_video_quality)
        self.lbl_video_format.setBuddy(self.combo_video_format)
        self.lbl_audio_quality.setBuddy(self.combo_audio_quality)
        self.lbl_audio_format.setBuddy(self.combo_audio_format)
#endif // QT_CONFIG(shortcut)

        self.retranslateUi(VideoPanel)

        self.tab_widget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(VideoPanel)
    # setupUi

    def retranslateUi(self, VideoPanel):
        self.lbl_video_quality.setText(QCoreApplication.translate("VideoPanel", u"Quality", None))
#if QT_CONFIG(tooltip)
        self.combo_video_quality.setToolTip(QCoreApplication.translate("VideoPanel", u"Video stream available on YouTube", None))
#endif // QT_CONFIG(tooltip)
        self.combo_video_quality.setPlaceholderText(QCoreApplication.translate("VideoPanel", u"No formats available", None))
        self.lbl_video_format.setText(QCoreApplication.translate("VideoPanel", u"Save as", None))
#if QT_CONFIG(tooltip)
        self.combo_video_format.setToolTip(QCoreApplication.translate("VideoPanel", u"Container of the final file", None))
#endif // QT_CONFIG(tooltip)
        self.tab_widget.setTabText(self.tab_widget.indexOf(self.video_tab), QCoreApplication.translate("VideoPanel", u"Video", None))
        self.lbl_audio_quality.setText(QCoreApplication.translate("VideoPanel", u"Quality", None))
#if QT_CONFIG(tooltip)
        self.combo_audio_quality.setToolTip(QCoreApplication.translate("VideoPanel", u"Audio stream available on YouTube", None))
#endif // QT_CONFIG(tooltip)
        self.combo_audio_quality.setPlaceholderText(QCoreApplication.translate("VideoPanel", u"No formats available", None))
        self.lbl_audio_format.setText(QCoreApplication.translate("VideoPanel", u"Save as", None))
#if QT_CONFIG(tooltip)
        self.combo_audio_format.setToolTip(QCoreApplication.translate("VideoPanel", u"Format of the final audio file", None))
#endif // QT_CONFIG(tooltip)
        self.tab_widget.setTabText(self.tab_widget.indexOf(self.audio_tab), QCoreApplication.translate("VideoPanel", u"Audio", None))
        self.lbl_destination.setText(QCoreApplication.translate("VideoPanel", u"Folder", None))
#if QT_CONFIG(accessibility)
        self.destination_edit.setAccessibleName(QCoreApplication.translate("VideoPanel", u"Download folder", None))
#endif // QT_CONFIG(accessibility)
        self.btn_change_destination.setText(QCoreApplication.translate("VideoPanel", u"Change\u2026", None))
        self.btn_open_file.setText(QCoreApplication.translate("VideoPanel", u"Open file", None))
        self.btn_open_folder.setText(QCoreApplication.translate("VideoPanel", u"Open folder", None))
        self.btn_outcome_settings.setText(QCoreApplication.translate("VideoPanel", u"Open settings", None))
        pass
    # retranslateUi

