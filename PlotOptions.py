from PyQt6.QtWidgets import QFrame, QCheckBox, QLabel, QHBoxLayout, QComboBox
from PyQt6.QtCore import Qt


class PlotOptions(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.initUI()

    def initUI(self):
        self.UDS_checkbox = QCheckBox()
        self.UDS_label = QLabel("Undeformed Shape")
        self.UDS_checkbox.setChecked(True)

        self.DS_checkbox = QCheckBox()
        self.DS_label = QLabel("Deformed Shape")

        self.NL_checkbox = QCheckBox()
        self.NL_label = QLabel("Node Labels")

        self.ML_checkbox = QCheckBox()
        self.ML_label = QLabel("Member Labels")

        self.LS_combobox = QComboBox()
        self.LS_combobox.setPlaceholderText("Load Step")
        self.LS_combobox.setCurrentIndex(-1)

        lyt = QHBoxLayout()

        lyt.addWidget(self.UDS_checkbox)
        lyt.addWidget(self.UDS_label)
        lyt.addWidget(self.DS_checkbox)
        lyt.addWidget(self.DS_label)
        lyt.addWidget(self.NL_checkbox)
        lyt.addWidget(self.NL_label)
        lyt.addWidget(self.ML_checkbox)
        lyt.addWidget(self.ML_label)
        lyt.addWidget(self.LS_combobox)

        self.setLayout(lyt)


