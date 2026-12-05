from PySide6.QtWidgets import QTextEdit
from PySide6.QtGui import QFont


class NoteEditor(QTextEdit):
    def __init__(self):
        super().__init__()

        self.setPlaceholderText("Start writing something...")
        self.setFont(QFont("Ubuntu Mono", 14))