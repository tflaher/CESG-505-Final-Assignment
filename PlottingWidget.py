from PyQt6.QtWidgets import QFrame, QVBoxLayout
from matplotlib.backends.backend_qtagg import FigureCanvas
from matplotlib.figure import Figure
import numpy as np
import pandas as pd

from UndeformedShapePlotter import *

class Plot(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.app_window = parent
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout(self)

        self.canvas = FigureCanvas(Figure())
        layout.addWidget(self.canvas)

        self.ax = self.canvas.figure.subplots()

        self.canvas.figure.subplots_adjust(
            left=0,
            right=1,
            bottom=0,
            top=1
        )

        self.update_plot()

    def load_data(self, file_path):
        """Load and process data only when a new file is selected."""

        self.nodes_df = pd.read_excel(file_path, sheet_name="Nodes")
        self.members_df = pd.read_excel(file_path, sheet_name="Members")
        self.displacements_df = pd.read_excel(
            file_path, sheet_name="Displacements"
        )

        self.nodes = self.nodes_df.to_numpy()

        self.minx = min(self.nodes[:, 1])
        self.maxx = max(self.nodes[:, 1])
        self.miny = min(self.nodes[:, 2])
        self.maxy = max(self.nodes[:, 2])

        self.members = self.members_df.to_numpy()
        self.displacements = self.displacements_df.to_numpy()

        self.time = self.displacements_df["time"].unique()

        # Precalculate displacement array
        self.disps = np.zeros((
            len(self.nodes),
            self.displacements.shape[1] - 1,
            len(self.time)
        ))

        for i in range(len(self.time)):
            start = i * len(self.nodes)
            end = (i + 1) * len(self.nodes)

            self.disps[:, :, i] = self.displacements[start:end, 1:]

    def update_plot(self, value=None):

        self.ax.clear()

        # Check whether a file has been selected
        if not self.app_window.file_path:
            self.ax.set_axis_off()
            self.canvas.draw_idle()
            return

        # Retrieve current amplification
        self.amp = self.app_window.amplification
        self.time_index = self.app_window.time_index


        if self.app_window.show_undeformed:
            self.ax.plot(
                self.nodes[:, 1],
                self.nodes[:, 2],
                marker='o',
                linestyle='',
                color='black',
                markersize=5
            )

            # Label nodes

            for i in range(len(self.nodes)):
                if self.app_window.show_nodes:
                    self.ax.annotate(
                        self.nodes[i, 0],
                        (self.nodes[i, 1], self.nodes[i, 2]),
                        fontsize=8,
                        xytext=(5, 5),
                        textcoords='offset points'
                    )

            # Plot members
            for i in range(len(self.members)):
                start_node = self.members[i, 1]
                end_node = self.members[i, 2]

                start = self.nodes[self.nodes[:, 0] == start_node]
                end = self.nodes[self.nodes[:, 0] == end_node]

                x1, y1 = start[0, 1], start[0, 2]
                x2, y2 = end[0, 1], end[0, 2]

                # Draw member
                self.ax.plot(
                    [x1, x2],
                    [y1, y2],
                    color='black',
                    linewidth=3
                )

                # Calculate midpoint
                x_mid = (x1 + x2) / 2
                y_mid = (y1 + y2) / 2

                # Add member label
                if self.app_window.show_members:
                    self.ax.annotate(
                        self.members[i, 0],
                        (x_mid, y_mid),
                        fontsize=5,
                        color='black',
                        ha='center',
                        va='center',
                        bbox=dict(
                            facecolor='white',
                            edgecolor='white',
                            boxstyle='square,pad=0.1'
                        )
                    )
        if self.app_window.show_deformed:
            for i in range(len(self.members)):
                start_node = self.members[i, 1]
                end_node = self.members[i, 2]

                # Retrieve node coordinates
                start = self.nodes[self.nodes[:, 0] == start_node]
                end = self.nodes[self.nodes[:, 0] == end_node]

                Qi = start[0, 1:3].astype(float)
                Qj = end[0, 1:3].astype(float)

                # Retrieve nodal displacements
                startdisp = self.disps[self.nodes[:, 0] == start_node, :, self.time_index][0]
                enddisp = self.disps[self.nodes[:, 0] == end_node, :, self.time_index][0]

            # Calculate deformed shape
                x_def, y_def = deformedShape(
                    Qi, Qj,
                    startdisp[1:4], enddisp[1:4],
                    self.amp
                )

                # Plot deformed member
                self.ax.plot(
                    x_def,
                    y_def,
                    color="red",
                    linewidth=2
                )

            self.ax.set_axis_off()


        self.ax.set_aspect('equal')


        self.ax.set_axis_off()
        self.ax.set_xlim(self.minx - 300, self.maxx + 300)
        self.ax.set_ylim(self.miny - 100, self.maxy + 100)

        self.canvas.draw_idle()