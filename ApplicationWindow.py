from PyQt6.QtWidgets import QWidget, QMainWindow, QMessageBox

from PlotOptions import *
from PlottingWidget import *
from SliderWidget import *
from FileWidget import *


class ApplicationWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.file_path= None
        self.amplification = 0
        self.show_undeformed = False
        self.show_deformed = False
        self.show_nodes = False
        self.show_members = False
        self.time_index = 0



        self.initUI()
        self.show()

    def initUI(self):
        central_widget = QWidget()

        lyt = QVBoxLayout(central_widget)

        self.plotoptions = PlotOptions(self)
        self.slider = Slider(self)
        self.plot = Plot(self)
        self.file_widget = FileWidget(self.plot, self)

        menubar = self.menuBar()
        helpmenu = menubar.addMenu("Help")

        about_action = helpmenu.addAction("About")
        about_action.triggered.connect(self.show_about)

        self.file_widget.file_selected.connect(self.update_file)
        self.file_widget.file_selected.connect(self.slider.enable_slider)
        self.file_widget.file_selected.connect(self.plotoptions.enable_boxes)
        self.file_widget.file_selected.connect(self.plotoptions.update_dropdown)
        self.slider.slider.valueChanged.connect(self.update_amp)
        self.slider.slider.valueChanged.connect(self.plot.update_plot)
        self.plotoptions.LS_combobox.currentIndexChanged.connect(self.update_index)



        lyt.addWidget(self.plotoptions)
        lyt.addWidget(self.plot)
        lyt.addWidget(self.slider)
        lyt.addWidget(self.file_widget)


        self.setCentralWidget(central_widget)

    def update_file(self, file_path):
        self.file_path = file_path

        self.show_undeformed = self.plotoptions.UDS_checkbox.isChecked()
        self.show_deformed = self.plotoptions.DS_checkbox.isChecked()
        self.show_nodes = self.plotoptions.NL_checkbox.isChecked()
        self.show_members = self.plotoptions.ML_checkbox.isChecked()
        self.time_index = self.plotoptions.LS_combobox.currentIndex()

        self.plot.load_data(self.file_path)

    def update_undeformed(self, checked):
        self.show_undeformed = checked
        self.plot.update_plot()

    def update_deformed(self, checked):
        self.show_deformed = checked
        self.plot.update_plot()

    def update_nodes(self, checked):
        self.show_nodes = checked
        self.plot.update_plot()

    def update_members(self, checked):
        self.show_members = checked
        self.plot.update_plot()

    def update_index(self):
        self.time_index = self.plotoptions.LS_combobox.currentIndex()
        self.plot.update_plot()

    def update_amp(self):
        self.amplification = self.slider.amplification

    def show_about(self):
        QMessageBox.information(
            self,
            "About",
            '''Welcome to The Deformed Shape Plotter.\n\n
            Use the "Select File" Button to import an Excel File. 
            Once, the file loads, an undeformed structure will appear. 
            You can manipulate the graphic using the various check boxes, 
            and the dropdown allows you to change the instantaneous 
            deformation at a given time. The slider below the graphic scales
            the deformed shape.\n\n
            When the graphic is how you like it, press the "Export Graphic" 
            button at the bottom.'''
        )

