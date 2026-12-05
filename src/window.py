from pathlib import Path

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QFileDialog,
    QMessageBox
)
from PySide6.QtGui import QAction, QActionGroup
from PySide6.QtCore import QSettings

from editor import NoteEditor
from settings import (
    DARK_THEME,
    LIGHT_THEME,
    THEMES,
    create_theme_palette,
    create_theme_stylesheet,
)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.current_file = None
        self.settings = QSettings()
        saved_theme = self.settings.value("appearance/theme", DARK_THEME)
        self.current_theme = (
            saved_theme if isinstance(saved_theme, str) and saved_theme in THEMES
            else DARK_THEME
        )

        self.setWindowTitle("Untitled - CatyOS Notepad")
        self.resize(1000, 650)

        self.editor = NoteEditor()
        self.setCentralWidget(self.editor)

        self.statusBar()

        self.editor.textChanged.connect(self.update_status)
        self.update_status()

        self.create_menu_bar()

        self.editor.document().modificationChanged.connect(
            self.update_title
        )

        self.apply_theme(self.current_theme)

    def update_status(self):
        text = self.editor.toPlainText()

        words = len(text.split())
        characters = len(text)
        lines = text.count("\n") + 1

        self.statusBar().showMessage(
            f"Words: {words}    Characters: {characters}    Lines: {lines}"
        )

    # Update window title
    def update_title(self):

        name = (
            Path(self.current_file).name
            if self.current_file
            else "Untitled"
        )

        marker = "*" if self.editor.document().isModified() else ""

        self.setWindowTitle(
            f"{marker}{name} - CatyOS Notepad"
        )

    # Unsaved changes confirmation
    def confirm_changes(self):

        if not self.editor.document().isModified():
            return True

        answer = QMessageBox.question(
            self,
            "Unsaved Changes",
            "Do you want to save your changes?",
            QMessageBox.Save |
            QMessageBox.Discard |
            QMessageBox.Cancel
        )

        if answer == QMessageBox.Save:
            return self.save_file()

        elif answer == QMessageBox.Discard:
            return True

        return False

    # New file
    def new_file(self):

        if not self.confirm_changes():
            return

        self.editor.clear()
        self.current_file = None
        self.editor.document().setModified(False)

        self.update_title()

    # Open file
    def open_file(self):

        if not self.confirm_changes():
            return

        path, _ = QFileDialog.getOpenFileName(
            self,
            "Open Note",
            str(Path.home()),
            "Text Files (*.txt);;Markdown Files (*.md);;All Files (*)",
            options=QFileDialog.Option.DontUseNativeDialog,
        )

        if path:

            try:
                content = Path(path).read_text(encoding="utf-8")

                self.editor.setPlainText(content)
                self.current_file = path

                self.editor.document().setModified(False)
                self.update_title()

            except (OSError, UnicodeError) as error:

                QMessageBox.critical(
                    self,
                    "Open Error",
                    str(error)
                )

    # Save file
    def save_file(self):

        if not self.current_file:
            return self.save_as()

        try:

            Path(self.current_file).write_text(
                self.editor.toPlainText(),
                encoding="utf-8"
            )

            self.editor.document().setModified(False)
            self.update_title()

            return True

        except OSError as error:

            QMessageBox.critical(
                self,
                "Save Error",
                str(error)
            )

            return False

    # Save As
    def save_as(self):

        path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Note",
            str(Path.home() / "Untitled.txt"),
            "Text Files (*.txt);;Markdown Files (*.md);;All Files (*)",
            options=QFileDialog.Option.DontUseNativeDialog,
        )

        if not path:
            return False

        self.current_file = path

        return self.save_file()

    # Menu Bar
    def create_menu_bar(self):

        menu_bar = self.menuBar()

        # FILE MENU
        file_menu = menu_bar.addMenu("File")

        file_actions = [
            ("New", self.new_file, "Ctrl+N"),
            ("Open", self.open_file, "Ctrl+O"),
            ("Save", self.save_file, "Ctrl+S"),
            ("Save As", self.save_as, "Ctrl+Shift+S"),
        ]

        for name, function, shortcut in file_actions:
            action = QAction(name, self)
            action.setShortcut(shortcut)
            action.triggered.connect(function)
            file_menu.addAction(action)

        file_menu.addSeparator()

        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # EDIT MENU
        edit_menu = menu_bar.addMenu("Edit")

        edit_actions = [
            ("Undo", self.editor.undo, "Ctrl+Z"),
            ("Redo", self.editor.redo, "Ctrl+Y"),
            ("Cut", self.editor.cut, "Ctrl+X"),
            ("Copy", self.editor.copy, "Ctrl+C"),
            ("Paste", self.editor.paste, "Ctrl+V"),
            ("Select All", self.editor.selectAll, "Ctrl+A"),
        ]

        for name, function, shortcut in edit_actions:
            action = QAction(name, self)
            action.setShortcut(shortcut)
            action.triggered.connect(function)
            edit_menu.addAction(action)

        # VIEW MENU
        view_menu = menu_bar.addMenu("View")

        wrap_action = QAction("Word Wrap", self)
        wrap_action.setCheckable(True)
        wrap_action.setChecked(True)

        wrap_action.triggered.connect(
            lambda checked: self.editor.setLineWrapMode(
                self.editor.LineWrapMode.WidgetWidth
                if checked else self.editor.LineWrapMode.NoWrap
            )
        )

        view_menu.addAction(wrap_action)

        theme_menu = view_menu.addMenu("Theme")
        theme_group = QActionGroup(self)
        theme_group.setExclusive(True)
        self.theme_actions = {}

        for theme, label in (
            (DARK_THEME, "Dark Theme"),
            (LIGHT_THEME, "Light Theme"),
        ):
            action = QAction(label, self)
            action.setCheckable(True)
            action.setChecked(theme == self.current_theme)
            action.triggered.connect(
                lambda checked, selected_theme=theme: (
                    self.apply_theme(selected_theme) if checked else None
                )
            )
            theme_group.addAction(action)
            theme_menu.addAction(action)
            self.theme_actions[theme] = action

        # HELP MENU
        help_menu = menu_bar.addMenu("Help")

        about_action = QAction("About CatyOS Notepad", self)
        about_action.triggered.connect(self.show_about)

        help_menu.addAction(about_action)

    def apply_theme(self, theme):
        if theme not in THEMES:
            raise ValueError(f"Unknown theme: {theme}")

        application = QApplication.instance()
        if application is None:
            raise RuntimeError("CatyOS Notepad requires a QApplication")

        self.current_theme = theme
        application.setPalette(create_theme_palette(theme))
        application.setStyleSheet(create_theme_stylesheet(theme))
        self.settings.setValue("appearance/theme", theme)

        for action_theme, action in self.theme_actions.items():
            action.setChecked(action_theme == theme)

    # About Dialog
    def show_about(self):

        QMessageBox.about(
            self,
            "About CatyOS Notepad",
            """
            <h2>CatyOS Notepad</h2>
            <p>A lightweight text editor developed by CatyOS.</p>
            <p>Version 0.1.0</p>
            <p>Developed by the CatyOS Project.</p>
            """
        )

    # Close application
    def closeEvent(self, event):

        if self.confirm_changes():
            event.accept()
        else:
            event.ignore()
            