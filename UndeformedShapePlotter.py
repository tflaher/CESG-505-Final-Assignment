import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

file = 'Frame.xlsx'
nodes_df = pd.read_excel(file, sheet_name="Nodes")
members_df = pd.read_excel(file, sheet_name="Members")
displacements_df = pd.read_excel(file, sheet_name="Displacements")

amplification = 2500

nodes = nodes_df.to_numpy()
members = members_df.to_numpy()
displace = displacements_df.to_numpy()
time = displacements_df["time"].unique()
steps = np.linspace(0, len(time), len(time)+1)
time_index = 500

disps = np.zeros((len(nodes), displace.shape[1]-1, len(time)))


for i in range(len(time)):
    start = i * len(nodes)
    end = (i + 1) * len(nodes)

    disps[:, :, i] = displace[
        start:end,
        1:
    ]

def deformedShape(Qi, Qj, ui, uj, amp):
    delta = Qj - Qi
    Le = np.linalg.norm(delta)

    se = delta / Le
    te = np.array([-se[1], se[0]])

    # Points along the original member
    pts = np.linspace(0, Le, 20)
    xi = pts / Le

    # Hermite shape functions
    N1 = 1 - 3 * xi ** 2 + 2 * xi ** 3
    N2 = Le * (xi - 2 * xi ** 2 + xi ** 3)
    N3 = 3 * xi ** 2 - 2 * xi ** 3
    N4 = Le * (xi ** 3 - xi ** 2)

    # Axial displacement (linear interpolation)
    us = (
            (1 - xi) * np.dot(ui[:2], se)
            + xi * np.dot(uj[:2], se)
    )

    # Transverse displacement (Hermite interpolation)
    ut = (
            N1 * np.dot(ui[:2], te)
            + N2 * ui[2]
            + N3 * np.dot(uj[:2], te)
            + N4 * uj[2]
    )

    # Original coordinates
    x = np.linspace(Qi[0], Qj[0], 20)
    y = np.linspace(Qi[1], Qj[1], 20)

    # Add amplified displacement
    x += amp * (us * se[0] + ut * te[0])
    y += amp * (us * se[1] + ut * te[1])

    return x, y





