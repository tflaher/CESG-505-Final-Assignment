from PyQt6.QtWidgets import QFrame, QSlider, QHBoxLayout, QLabel
from PyQt6.QtCore import Qt

class Slider(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.initUI()

    def initUI(self):
        self.slider = QSlider(Qt.Orientation.Horizontal)

        lyt = QHBoxLayout()
        lyt.addWidget(QLabel("Deformation Scale:"))
        lyt.addWidget(self.slider)
        self.setLayout(lyt)



