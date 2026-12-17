
import os
from PyQt6.QtWidgets import QFrame, QPushButton, QFileDialog, QLabel, QGridLayout
from PyQt6.QtCore import Qt, pyqtSignal

class FileWidget(QFrame):

    file_selected = pyqtSignal(str)

    def __init__(self, plot_widget, parent=None):
        super().__init__(parent)

        self.plot_widget = plot_widget
        self.file_name = None

        self.initUI()

    def initUI(self):
        lyt = QGridLayout()

        self.file_button = QPushButton("Select File")
        self.file_label = QLabel("No File Selected")
        self.file_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.file_button.clicked.connect(self.openFile)

        self.export_button = QPushButton("Export Graphic")
        self.export_button.setEnabled(False)
        self.export_button.clicked.connect(self.export)

        lyt.addWidget(self.file_button, 0, 0, 1, 1)
        lyt.addWidget(self.file_label, 0, 1, 1, 3)
        lyt.addWidget(self.export_button, 1, 0, 1, 4)

        self.setLayout(lyt)

    def openFile(self):
        file_path1, _ = QFileDialog.getOpenFileName(
            self,
            "Select a File",
            "",
            "Excel Files (*.xlsx)"
        )

        if file_path1:
            self.file_name = os.path.basename(file_path1)
            self.file_label.setText(self.file_name)
            self.export_button.setEnabled(True)
            self.file_selected.emit(file_path1)
        else:
            self.file_name = None
            self.file_label.setText("No File Selected")
            self.export_button.setEnabled(False)

    def export(self):
        file_path2, selected_filter = QFileDialog.getSaveFileName(
            self,
            "Export Figure",
            "",
            "PDF Files (*.pdf);;PNG Files (*.png)"
        )

        if file_path2:
            if selected_filter == "PDF Files (*.pdf)":
                if not file_path2.lower().endswith(".pdf"):
                    file_path2 += ".pdf"

                self.plot_widget.canvas.figure.savefig(
                    file_path2,
                    format="pdf"
                )

            elif selected_filter == "PNG Files (*.png)":
                if not file_path2.lower().endswith(".png"):
                    file_path2 += ".png"

                self.plot_widget.canvas.figure.savefig(
                    file_path2,
                    format="png",
                    dpi=300
                )
