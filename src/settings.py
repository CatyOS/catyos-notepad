from PySide6.QtGui import QColor, QPalette


DARK_THEME = "dark"
LIGHT_THEME = "light"

THEMES = {
    DARK_THEME: {
        "window": "#111318",
        "surface": "#191D25",
        "raised": "#252B36",
        "editor": "#111318",
        "text": "#E8EAF0",
        "muted": "#A0A7B4",
        "border": "#303744",
        "accent": "#3478F6",
        "accent_hover": "#2467E5",
        "selection": "#3478F6",
        "tooltip": "#252B36",
    },
    LIGHT_THEME: {
        "window": "#F4F6FA",
        "surface": "#FFFFFF",
        "raised": "#E9EDF5",
        "editor": "#FFFFFF",
        "text": "#202633",
        "muted": "#5E6878",
        "border": "#D4DBE7",
        "accent": "#2869D8",
        "accent_hover": "#1D57BC",
        "selection": "#2869D8",
        "tooltip": "#FFFFFF",
    },
}


def create_theme_palette(theme):
    colors = THEMES[theme]
    palette = QPalette()

    palette.setColor(QPalette.ColorRole.Window, QColor(colors["window"]))
    palette.setColor(QPalette.ColorRole.WindowText, QColor(colors["text"]))
    palette.setColor(QPalette.ColorRole.Base, QColor(colors["editor"]))
    palette.setColor(QPalette.ColorRole.AlternateBase, QColor(colors["surface"]))
    palette.setColor(QPalette.ColorRole.Text, QColor(colors["text"]))
    palette.setColor(QPalette.ColorRole.Button, QColor(colors["raised"]))
    palette.setColor(QPalette.ColorRole.ButtonText, QColor(colors["text"]))
    palette.setColor(QPalette.ColorRole.Highlight, QColor(colors["selection"]))
    palette.setColor(QPalette.ColorRole.HighlightedText, QColor("#FFFFFF"))
    palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(colors["tooltip"]))
    palette.setColor(QPalette.ColorRole.ToolTipText, QColor(colors["text"]))
    palette.setColor(QPalette.ColorRole.PlaceholderText, QColor(colors["muted"]))
    palette.setColor(QPalette.ColorRole.Mid, QColor(colors["border"]))

    return palette


def create_theme_stylesheet(theme):
    colors = THEMES[theme]
    return f"""
        QMainWindow, QDialog, QMessageBox, QFileDialog {{
            background-color: {colors["window"]};
            color: {colors["text"]};
        }}

        QTextEdit {{
            background-color: {colors["editor"]};
            color: {colors["text"]};
            border: none;
            padding: 25px;
            selection-background-color: {colors["selection"]};
            font-size: 14px;
        }}

        QMenuBar {{
            background-color: {colors["surface"]};
            color: {colors["text"]};
            border-bottom: 1px solid {colors["border"]};
        }}

        QMenuBar::item {{
            background: transparent;
            padding: 6px 10px;
        }}

        QMenuBar::item:selected, QMenuBar::item:pressed {{
            background-color: {colors["raised"]};
            color: {colors["text"]};
        }}

        QMenu {{
            background-color: {colors["surface"]};
            color: {colors["text"]};
            border: 1px solid {colors["border"]};
            padding: 4px;
        }}

        QMenu::item {{
            padding: 6px 28px 6px 10px;
            border-radius: 3px;
        }}

        QMenu::item:selected {{
            background-color: {colors["accent"]};
            color: #FFFFFF;
        }}

        QMenu::separator {{
            height: 1px;
            background: {colors["border"]};
            margin: 4px 6px;
        }}

        QStatusBar {{
            background-color: {colors["surface"]};
            color: {colors["muted"]};
            border-top: 1px solid {colors["border"]};
            padding: 5px;
        }}

        QStatusBar::item {{
            border: none;
        }}

        QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox {{
            background-color: {colors["surface"]};
            color: {colors["text"]};
            border: 1px solid {colors["border"]};
            border-radius: 4px;
            padding: 5px;
        }}

        QPushButton {{
            background-color: {colors["raised"]};
            color: {colors["text"]};
            border: 1px solid {colors["border"]};
            border-radius: 4px;
            padding: 6px 14px;
        }}

        QPushButton:hover {{
            background-color: {colors["accent_hover"]};
            color: #FFFFFF;
            border-color: {colors["accent_hover"]};
        }}

        QTreeView, QListView, QTableView {{
            background-color: {colors["surface"]};
            color: {colors["text"]};
            alternate-background-color: {colors["raised"]};
            border: 1px solid {colors["border"]};
            selection-background-color: {colors["selection"]};
            selection-color: #FFFFFF;
        }}

        QHeaderView::section {{
            background-color: {colors["raised"]};
            color: {colors["text"]};
            border: none;
            border-bottom: 1px solid {colors["border"]};
            padding: 5px;
        }}
    """
