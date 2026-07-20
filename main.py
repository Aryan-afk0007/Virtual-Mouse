import sys

from PyQt5.QtWidgets import QApplication

from ui import MainWindow
from virtual_mouse import HandMouseController


def main():

    app = QApplication(sys.argv)

    mouse_controller = HandMouseController()

    window = MainWindow(mouse_controller)
    window.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
    