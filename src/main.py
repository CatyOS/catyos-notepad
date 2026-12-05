import sys

from PySide6.QtWidgets import QApplication
from window import MainWindow


app = QApplication(sys.argv)

app.setApplicationName("CatyOS Notepad")
app.setOrganizationName("CatyOS")

window = MainWindow()
window.show()

sys.exit(app.exec())