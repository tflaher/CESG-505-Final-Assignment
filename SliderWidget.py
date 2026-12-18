from PyQt6.QtWidgets import QFrame, QSlider,QHBoxLayout, QLabel
from PyQt6.QtCore import Qt

class Slider(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.app_window = parent
        self.filepath = None

        self.initUI()

    def initUI(self):
        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setEnabled(False)
        self.slider.setMinimum(10)
        self.slider.setMaximum(250)

        self.amplification = self.slider.value()
        self.slider.sliderMoved.connect(self.update)

        lyt = QHBoxLayout()
        lyt.addWidget(QLabel("Deformation Scale:"))
        lyt.addWidget(self.slider)
        self.setLayout(lyt)

    def enable_slider(self, file_path):
        self.filepath = file_path
        self.slider.setEnabled(bool(file_path))

    def update(self, value):
        self.amplification = self.slider.value()


