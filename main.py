import sys

from ApplicationWindow import *

from PyQt6.QtWidgets import QApplication


def main():

    qapp = QApplication(sys.argv)

    app = ApplicationWindow()
    app.show()
    app.activateWindow()
    app.raise_()
    qapp.exec()
    sys.exit()


if __name__ == "__main__":
    main()



