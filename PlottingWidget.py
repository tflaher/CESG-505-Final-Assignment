from PyQt6.QtWidgets import QFrame, QVBoxLayout
from matplotlib.backends.backend_qtagg import FigureCanvas
from matplotlib.figure import Figure
import numpy as np
import pandas as pd


class Plot(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.app_window = parent
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout(self)

        self.canvas = FigureCanvas(Figure(figsize=(3, 5)))
        layout.addWidget(self.canvas)

        self.ax = self.canvas.figure.subplots()

        self.update_plot()

    def update_plot(self, value=None):

        self.ax.clear()

        # Check whether a file has been selected
        if not self.app_window.file_path:
            self.ax.set_axis_off()
            self.canvas.draw_idle()
            return

        # Retrieve current amplification
        self.amp = self.app_window.amplification


        self.nodes_df = pd.read_excel(self.app_window.file_path, sheet_name="Nodes")
        self.members_df = pd.read_excel(self.app_window.file_path, sheet_name="Members")
        self.displacements_df = pd.read_excel(self.app_window.file_path, sheet_name="Displacements")

        self.nodes = self.nodes_df.to_numpy()
        self.members = self.members_df.to_numpy()
        self.displacements = self.displacements_df.to_numpy()
        self.time = self.displacements_df["time"].unique()
        self.steps = np.linspace(0, len(self.time), len(self.time)+1)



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
                        fontsize=8,
                        color='black',
                        ha='center',
                        va='center',
                        bbox=dict(
                            facecolor='white',
                            edgecolor='white',
                            boxstyle='square,pad=0.1'
                        )
                    )

            self.ax.set_aspect('equal')

            self.ax.set_axis_off()

            # Plot nodes and members here

            self.ax.set_aspect('equal')

        else:
            self.ax.clear()
            self.ax.set_axis_off()

        self.canvas.draw_idle()