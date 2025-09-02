import argparse
import os
import sys
import numpy as np
import nibabel as nib
from skimage.measure import marching_cubes
from vedo import Mesh, Plotter, settings, printc
from matplotlib import pyplot as plt
from PIL import Image

import imageio.v2 as imageio
import trimesh

obj = "/Users/aarthimuthukumar/Documents/Medical School/Research Papers/Augmented Reality/liver.obj"
mesh = trimesh.load(obj)
verts = mesh.vertices


# for every y-z coordinate-plane iterate through the x values:
#     if "c" pressed, remove 1 plance, we discretize in 10 steps for easy math

# Initialize figure and 3D axis
fig = plt.figure(figsize=(8, 7))
ax = fig.add_subplot(111, projection="3d")
sc = ax.scatter(verts[:, 0], verts[:, 1], verts[:, 2], c="blue", s=1, alpha=0.8)
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
# ax.set_title("OBJ vertices")

# State for plane subtraction
x_min, x_max = verts[:, 0].min(), verts[:, 0].max()
x_step = (x_max - x_min) / 10  # Divide x-range into 10 steps
current_x = x_min


def on_key(event):
    global current_x, verts, sc
    print(x_min, current_x, x_max, x_step)
    if event.key == " ":  # Spacebar to subtract plane
        # Update plane position
        current_x += x_step 
        if current_x > x_max:
            current_x = x_min  # Reset if beyond bounds
            verts = mesh.vertices  # Reset vertices
        else:
            # Filter vertices to keep those where x > current_x
            mask = verts[:, 0] > current_x
            verts = verts[mask]

        # Update scatter plot
        sc._offsets3d = (verts[:, 0], verts[:, 1], verts[:, 2])
        ax.set_title(f"OBJ vertices (x < {current_x:.2f})")
        plt.draw()

# Connect the key press event
fig.canvas.mpl_connect("key_press_event", on_key)

plt.show()