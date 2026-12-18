from PyQt6.QtWidgets import QFrame, QCheckBox, QLabel, QHBoxLayout, QComboBox
from PyQt6.QtCore import Qt
import pandas as pd
import numpy as np


class PlotOptions(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.app_window = parent

        self.initUI()

    def initUI(self):
        self.UDS_checkbox = QCheckBox()
        self.UDS_label = QLabel("Undeformed Shape")
        self.UDS_checkbox.setChecked(True)
        self.UDS_checkbox.setEnabled(False)
        self.UDS_checkbox.toggled.connect(self.toggleUndeformed)



        self.DS_checkbox = QCheckBox()
        self.DS_label = QLabel("Deformed Shape")
        self.DS_checkbox.setEnabled(False)
        self.DS_checkbox.toggled.connect(self.toggleDeformed)

        self.NL_checkbox = QCheckBox()
        self.NL_label = QLabel("Node Labels")
        self.NL_checkbox.setEnabled(False)
        self.NL_checkbox.toggled.connect(self.toggleNodes)

        self.ML_checkbox = QCheckBox()
        self.ML_label = QLabel("Member Labels")
        self.ML_checkbox.setEnabled(False)
        self.ML_checkbox.toggled.connect(self.toggleMembers)



        self.LS_combobox = QComboBox()
        self.LS_combobox.setPlaceholderText("Time Step")
        self.LS_combobox.setCurrentIndex(-1)


        lyt = QHBoxLayout()

        lyt.addWidget(self.UDS_label)
        lyt.addWidget(self.UDS_checkbox)
        lyt.addWidget(self.DS_label)
        lyt.addWidget(self.DS_checkbox)
        lyt.addWidget(self.NL_label)
        lyt.addWidget(self.NL_checkbox)
        lyt.addWidget(self.ML_label)
        lyt.addWidget(self.ML_checkbox)
        lyt.addWidget(self.LS_combobox)

        self.setLayout(lyt)


    def enable_boxes(self):
        self.UDS_checkbox.setEnabled(True)
        self.DS_checkbox.setEnabled(True)
        self.NL_checkbox.setEnabled(True)
        self.ML_checkbox.setEnabled(True)

    def toggleUndeformed(self, checked):
        self.app_window.show_undeformed = checked
        self.app_window.plot.update_plot()

    def toggleDeformed(self, checked):
        self.app_window.show_deformed = checked
        self.app_window.plot.update_plot()

    def toggleNodes(self, checked):
        self.app_window.show_nodes = checked
        self.app_window.plot.update_plot()

    def toggleMembers(self, checked):
        self.app_window.show_members = checked
        self.app_window.plot.update_plot()

    def update_dropdown(self):
        self.data_df = pd.read_excel(self.app_window.file_path, sheet_name="Displacements")
        self.time = self.data_df["time"].unique()
        self.LS_combobox.addItems([('t = '+ str(t) + ' s') for t in self.time])
        self.LS_combobox.setCurrentIndex(0)

