from PyQt6.QtWidgets import QWidget, QMainWindow, QVBoxLayout

from PlotOptions import *
from PlottingWidget import *
from SliderWidget import *
from FileWidget import *


class ApplicationWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.initUI()
        self.show()

    def initUI(self):
        central_widget = QWidget()

        lyt = QVBoxLayout(central_widget)

        self.plotoptions = PlotOptions(self)
        self.plot = Plot(self)
        self.slider = Slider(self)
        self.file_widget = FileWidget(self.plot)


        lyt.addWidget(self.plotoptions)
        lyt.addWidget(self.plot)
        lyt.addWidget(self.slider)
        lyt.addWidget(self.file_widget)


        self.setCentralWidget(central_widget)
