import os

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon


# ------------------------------------------
# Canvas setup
# ------------------------------------------

W, H = 1200, 1800
DPI = 300
np.random.seed(1971)

fig, ax = plt.subplots(figsize=(8, 12), dpi=DPI)
fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
fig.patch.set_facecolor("#06110E")

ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis("off")


# ------------------------------------------
# 1. Cinematic green background
# ------------------------------------------

gradient = np.zeros((H, W, 3), dtype=float)

for y in range(H):
    t = y / (H - 1)
    gradient[y, :, 0] = 0.018 + 0.012 * t
    gradient[y, :, 1] = 0.045 + 0.175 * t
    gradient[y, :, 2] = 0.040 + 0.052 * t

ax.imshow(
    gradient,
    extent=[0, W, 0, H],
    origin="lower",
    aspect="auto",
    zorder=0,
)

# Soft vignette keeps attention on the center of the poster.
yy, xx = np.mgrid[0:H, 0:W]
distance = np.sqrt(
    ((xx - W / 2) / (W * 0.72)) ** 2
    + ((yy - H * 0.48) / (H * 0.82)) ** 2
)
vignette = np.clip(distance - 0.38, 0, 1)
vignette_rgba = np.zeros((H, W, 4))
vignette_rgba[:, :, 0:3] = (1.0, 1.0, 1.0)
vignette_rgba[:, :, 3] = vignette * 0.20
ax.imshow(
    vignette_rgba,
    origin="lower",
    extent=[0, W, 0, H],
    aspect="auto",
    zorder=1,
)


# ------------------------------------------
# 2. Restrained circuit details
# ------------------------------------------

for _ in range(20):
    x = np.random.randint(35, W - 35)
    y = np.random.randint(220, H - 220)
    length = np.random.randint(55, 155)

    ax.plot(
        [x, x, min(W - 20, x + length)],
        [y, y + 28, y + 28],
        color="#63C99A",
        alpha=0.10,
        linewidth=0.9,
        zorder=2,
    )

    ax.scatter(
        min(W - 20, x + length),
        y + 28,
        s=5,
        color="#A8FFD5",
        alpha=0.35,
        zorder=2,
    )


# ------------------------------------------
# 3. Red sun with refined glow
# ------------------------------------------

SUN_X = 600
SUN_Y = 920

for radius, alpha in [
    (270, 0.018),
    (245, 0.045),
    (220, 0.090),
    (195, 1.0),
]:
    ax.add_patch(Circle(
        (SUN_X, SUN_Y),
        radius,
        color="#F20D36",
        alpha=alpha,
        zorder=3,
    ))

# Short rays stay secondary to the memorial silhouette.
for angle in np.linspace(0, 2 * np.pi, 24, endpoint=False):
    x1 = SUN_X + 205 * np.cos(angle)
    y1 = SUN_Y + 205 * np.sin(angle)
    x2 = SUN_X + 258 * np.cos(angle)
    y2 = SUN_Y + 258 * np.sin(angle)

    ax.plot(
        [x1, x2],
        [y1, y2],
        color="#FF604E",
        alpha=0.10,
        linewidth=1.2,
        zorder=2,
    )


# ------------------------------------------
# 4. National Martyrs' Memorial
# ------------------------------------------

BASE_Y = 270
heights = [340, 440, 540, 660, 540, 440, 340]
widths = [62, 72, 82, 90, 82, 72, 62]

for i, (height, width) in enumerate(zip(heights, widths)):
    base_x = SUN_X + (i - 3) * 64
    top_x = SUN_X + (i - 3) * 22
    blade = Polygon(
        [
            (base_x - width / 2, BASE_Y),
            (base_x + width / 2, BASE_Y),
            (top_x + 9, BASE_Y + height),
            (top_x - 9, BASE_Y + height),
        ],
        closed=True,
        facecolor="#07130F",
        edgecolor="#739B86",
        linewidth=1.0,
        alpha=0.98,
        zorder=8 + i,
    )
    ax.add_patch(blade)

# A restrained red edge on the tallest blade gives the flag motif
# a clear relationship to the rest of the composition.
ax.plot(
    [600 - 9, 600 - 9],
    [BASE_Y, BASE_Y + heights[3]],
    color="#E43A4F",
    alpha=0.42,
    linewidth=1.2,
    zorder=15,
)


# ------------------------------------------
# 5. Ground silhouette
# ------------------------------------------

ax.add_patch(Polygon(
    [
        (0, 0),
        (0, 290),
        (180, 252),
        (380, 284),
        (600, 242),
        (820, 278),
        (1030, 248),
        (1200, 290),
        (1200, 0),
    ],
    closed=True,
    color="#06110E",
    zorder=18,
))


# ------------------------------------------
# 6. Stars and particles
# ------------------------------------------

for _ in range(70):
    x = np.random.randint(20, W - 20)
    y = np.random.randint(180, H - 110)
    size = np.random.uniform(1.2, 5.8)
    ax.scatter(
        x,
        y,
        s=size,
        color="#C7F8D9",
        alpha=np.random.uniform(0.12, 0.48),
        zorder=20,
    )


# ------------------------------------------
# 7. Poster typography
# ------------------------------------------

ax.text(
    600, 1710,
    "BANGLADESH",
    ha="center",
    va="center",
    color="#C8EAD5",
    fontsize=18,
    fontweight="bold",
    fontfamily="DejaVu Sans",
    zorder=30,
)

ax.plot(
    [430, 770],
    [1640, 1640],
    color="#79B998",
    alpha=0.38,
    linewidth=1,
    zorder=30,
)

ax.text(
    600, 1515,
    "16",
    ha="center",
    va="center",
    color="#FFFFFF",
    fontsize=92,
    fontweight="bold",
    fontfamily="DejaVu Sans",
    zorder=30,
)

ax.text(
    600, 1392,
    "DECEMBER",
    ha="center",
    va="center",
    color="#FF344B",
    fontsize=36,
    fontweight="bold",
    fontfamily="DejaVu Sans",
    zorder=30,
)

ax.text(
    600, 1295,
    "VICTORY DAY",
    ha="center",
    va="center",
    color="#FFFFFF",
    fontsize=46,
    fontweight="bold",
    fontfamily="DejaVu Sans",
    zorder=30,
)

ax.text(
    600, 1185,
    "1971  —  2026",
    ha="center",
    va="center",
    color="#C9E9D5",
    fontsize=20,
    fontfamily="DejaVu Sans",
    zorder=30,
)

# Small, restrained Bangladesh flag accent
ax.add_patch(Polygon(
    [(515, 1128), (555, 1128), (555, 1108), (515, 1108)],
    closed=True,
    facecolor="#006A4E",
    edgecolor="none",
    zorder=30,
))
ax.add_patch(Circle(
    (536, 1118),
    7,
    facecolor="#F42A41",
    edgecolor="none",
    zorder=31,
))


# ------------------------------------------
# 8. Bottom typography
# ------------------------------------------

ax.plot(
    [470, 730],
    [195, 195],
    color="#79B998",
    alpha=0.38,
    linewidth=1,
    zorder=30,
)

ax.text(
    600, 135,
    "THE PRICE OF FREEDOM",
    ha="center",
    va="center",
    color="#E5F5EA",
    fontsize=22,
    fontweight="bold",
    fontfamily="DejaVu Sans",
    zorder=30,
)

ax.text(
    600, 88,
    "HONOUR THE PAST  •  INSPIRE THE FUTURE",
    ha="center",
    va="center",
    color="#79B998",
    fontsize=11,
    fontfamily="DejaVu Sans",
    zorder=30,
)


# ------------------------------------------
# 9. Export
# ------------------------------------------

os.makedirs("output", exist_ok=True)

plt.savefig(
    "output/victory_poster.png",
    dpi=DPI,
    bbox_inches=None,
    pad_inches=0,
    facecolor="#06110E",
)

plt.close(fig)

print("===================================")
print(" VICTORY POSTER GENERATED!")
print("===================================")
print("File: output/victory_poster.png")
print("Resolution: 2400 x 3600 pixels")
print("Edge-to-edge canvas: YES")
