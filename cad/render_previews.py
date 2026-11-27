#!/usr/bin/env python3
"""Render preview PNGs for every STL in cad/stl into images/."""
import glob
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import trimesh
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "images"))
os.makedirs(OUT, exist_ok=True)

LIGHT = np.array([0.5, -0.7, 0.9])
LIGHT = LIGHT / np.linalg.norm(LIGHT)


def render(stl_path, png_path, elev=24, azim=-58):
    mesh = trimesh.load(stl_path)
    tris = mesh.triangles  # (F, 3, 3)
    normals = mesh.face_normals
    shade = np.clip(normals @ LIGHT, 0, 1)
    base = np.array([0.23, 0.45, 0.72])  # steel blue
    colors = 0.25 + 0.75 * shade[:, None] * base + 0.25 * (1 - shade[:, None]) * base

    fig = plt.figure(figsize=(6, 6), dpi=140)
    ax = fig.add_subplot(111, projection="3d")
    pc = Poly3DCollection(tris, facecolors=colors, edgecolors="none")
    ax.add_collection3d(pc)
    ext = mesh.extents.max()
    c = mesh.bounds.mean(axis=0)
    r = ext * 0.62
    ax.set_xlim(c[0] - r, c[0] + r)
    ax.set_ylim(c[1] - r, c[1] + r)
    ax.set_zlim(c[2] - r, c[2] + r)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=elev, azim=azim)
    ax.set_axis_off()
    fig.patch.set_facecolor("#0d1117")
    name = os.path.splitext(os.path.basename(stl_path))[0]
    ax.set_title(name, color="#c9d1d9", fontsize=13, pad=8, family="monospace")
    fig.tight_layout()
    fig.savefig(png_path, facecolor=fig.get_facecolor(), bbox_inches="tight")
    plt.close(fig)
    print(png_path)


for stl in sorted(glob.glob(os.path.join(HERE, "stl", "*.stl"))):
    render(stl, os.path.join(OUT, os.path.splitext(os.path.basename(stl))[0] + ".png"))
