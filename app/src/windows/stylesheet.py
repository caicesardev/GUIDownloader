from string import Template

TEXT_FONT = "Atkinson Hyperlegible Next"
TITLE_FONT = "Bagel Fat One"

SHARED_COLORS = {
    "ink": "#14110f",
    "white": "#ffffff",
    "primary": "#ff8a1f",
    "primary_hover": "#ffa24d",
    "selected": "#ffd91a",
    "success": "#2fd07f",
    "failure": "#ff9ec7",
}
LIGHT_COLORS = {
    "page": "#4a63ff",
    "card": "#ffffff",
    "line": "#14110f",
    "text": "#14110f",
    "muted": "#5a5450",
    "field": "#ffffff",
    "button": "#ffffff",
    "button_hover": "#fff3b0",
    "disabled": "#eeebe6",
    "disabled_line": "#a39d97",
    "disabled_text": "#6d6762",
    "danger": "#c0261c",
    "focus": "#2b46f0",
    "arrow": "light",
}
DARK_COLORS = {
    "page": "#28307c",
    "card": "#1b1922",
    "line": "#f6f1e7",
    "text": "#f6f1e7",
    "muted": "#bdb7c6",
    "field": "#2a2734",
    "button": "#373344",
    "button_hover": "#4d4760",
    "disabled": "#24212c",
    "disabled_line": "#6b6577",
    "disabled_text": "#9a94a6",
    "danger": "#ff9d94",
    "focus": "#8fa0ff",
    "arrow": "dark",
}
STYLESHEET = Template("""
QAbstractItemView, QMenu, QMessageBox, QToolTip { font-family: "$text_font"; }
QWidget#central_widget, QDialog#Settings { background: $page; }
QDialog#About, QMessageBox { background: $card; }
QLabel, QCheckBox { color: $text; }
QLabel#lbl_settings_description { color: $white; font-weight: 700; }
QLabel[muted="true"] { color: $muted; }
QLabel#lbl_url_error { color: $danger; font-weight: 700; }
QLabel#lbl_outcome_title { font-weight: 700; }
OutlinedLabel { font-family: "$title_font"; font-size: 34px; }
QLabel#lbl_title, QLabel#lbl_empty_title, QLabel#lbl_failure_title, QLabel#lbl_loading {
    font-family: "$title_font";
    font-size: 24px;
}
QLabel#lbl_progress { font-family: "$title_font"; font-size: 20px; }
QLabel#lbl_title { font-size: 20px; }
QLabel#lbl_thumbnail { background: $disabled; border: 3px solid $line; border-radius: 10px; }

HardShadowCard, HardShadowGroupBox {
    background: $card;
    border: 3px solid $line;
    border-radius: 14px;
    margin: 0 6px 6px 0;
    qproperty-shadowColor: $line;
}
HardShadowGroupBox { margin-top: 14px; padding: 16px 6px 4px 6px; font-weight: 700; }
HardShadowGroupBox::title {
    subcontrol-origin: margin;
    left: 14px;
    padding: 2px 10px;
    background: $selected;
    color: $ink;
    border: 3px solid $line;
    border-radius: 8px;
}

QPushButton {
    background: $button;
    color: $text;
    border: 3px solid $line;
    border-radius: 10px;
    padding: 2px 14px;
    font-weight: 700;
}
HardShadowButton { margin: 0 4px 4px 0; qproperty-shadowColor: $line; }
HardShadowButton:pressed { margin: 4px 0 0 4px; }
HardShadowButton:disabled { margin: 0 4px 4px 0; }
QPushButton:hover { background: $button_hover; }
QPushButton:focus { border-color: $focus; }
QPushButton#btn_settings:focus, QPushButton#btn_about:focus, QDialog#Settings > QPushButton:focus {
    border-color: $selected;
}
QPushButton:disabled { background: $disabled; color: $disabled_text; border-color: $disabled_line; }
QPushButton#btn_download, QPushButton#btn_retry { font-family: "$title_font"; font-weight: 400; }
QPushButton#btn_download { font-size: 24px; }
QPushButton#btn_retry { font-size: 17px; }
QPushButton[primary="true"] { background: $primary; color: $ink; }
QPushButton[primary="true"]:hover { background: $primary_hover; }
QPushButton[primary="true"]:disabled { background: $disabled; color: $disabled_text; }

QLineEdit, QComboBox {
    background: $field;
    color: $text;
    border: 3px solid $line;
    border-radius: 10px;
    padding: 2px 10px;
    selection-background-color: $selected;
    selection-color: $ink;
}
QLineEdit { margin-bottom: 4px; }
QLineEdit:focus, QComboBox:focus { border-color: $focus; }
QLineEdit:disabled, QComboBox:disabled {
    background: $disabled;
    color: $disabled_text;
    border-color: $disabled_line;
}
QComboBox:hover { background: $button_hover; }
QComboBox::drop-down { border: none; width: 34px; }
QComboBox::down-arrow { image: url(:/res/images/arrow-$arrow.svg); width: 16px; height: 16px; }
QComboBox QAbstractItemView {
    background: $field;
    color: $text;
    border: 3px solid $line;
    outline: none;
    padding: 4px;
}
QComboBox QAbstractItemView::item { min-height: 30px; padding: 0 8px; border-radius: 6px; }
QComboBox QAbstractItemView::item:hover, QComboBox QAbstractItemView::item:selected {
    background: $selected;
    color: $ink;
}

QTabWidget::pane { border: none; }
QTabBar::tab {
    background: $button;
    color: $text;
    border: 3px solid $line;
    border-radius: 10px;
    margin-right: 10px;
    padding: 6px 20px;
    font-weight: 700;
}
QTabBar::tab:hover { background: $button_hover; }
QTabBar::tab:selected { background: $selected; color: $ink; }
QTabBar::tab:focus { border-color: $focus; }
QTabBar::tab:disabled { background: $disabled; color: $disabled_text; border-color: $disabled_line; }

QFrame#outcome_frame { border: 3px solid $line; border-radius: 12px; }
QFrame#outcome_frame[outcome="success"] { background: $success; }
QFrame#outcome_frame[outcome="failure"] { background: $failure; }
QFrame#outcome_frame QLabel { color: $ink; }
QFrame#outcome_frame QPushButton { background: $white; color: $ink; border-color: $ink; qproperty-shadowColor: $ink; }
QFrame#outcome_frame QPushButton:hover { background: $selected; }

QToolTip { background: $selected; color: $ink; border: 2px solid $ink; padding: 4px; }
""")


def build_stylesheet(is_dark: bool) -> str:
    theme_colors = DARK_COLORS if is_dark else LIGHT_COLORS
    return STYLESHEET.substitute(SHARED_COLORS, text_font=TEXT_FONT, title_font=TITLE_FONT, **theme_colors)
