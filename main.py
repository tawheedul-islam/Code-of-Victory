
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon

# ==========================================
# CODE OF VICTORY | BANGLADESH 2026
# VERSION 1.3 — CLEAN EDGE-TO-EDGE EDITION
# ==========================================

W, H = 1200, 1800
DPI = 300

np.random.seed(42)

# Create full-size poster canvas
fig, ax = plt.subplots(figsize=(8, 12), dpi=DPI)

# Remove all external margins
fig.subplots_adjust(
    left=0,
    right=1,
    bottom=0,
    top=1
)

fig.patch.set_facecolor("#06110E")

ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis("off")

# ------------------------------------------
# 1. CINEMATIC GREEN BACKGROUND
# ------------------------------------------

gradient = np.zeros((H, W, 3))

for y in range(H):
    t = y / H

    gradient[y, :, 0] = 0.015 + 0.015 * t
    gradient[y, :, 1] = 0.055 + 0.19 * t
    gradient[y, :, 2] = 0.045 + 0.035 * t

ax.imshow(
    gradient,
    extent=[0, W, 0, H],
    origin="lower",
    aspect="auto",
    zorder=0
)

# ------------------------------------------
# 2. DIGITAL CIRCUIT PATTERN
# ------------------------------------------

for i in range(32):

    x = np.random.randint(30, W - 30)
    y = np.random.randint(150, H - 150)
    length = np.random.randint(50, 180)

    ax.plot(
        [x, x, x + length],
        [y, y + 35, y + 35],
        color="#63C99A",
        alpha=0.17,
        linewidth=1,
        zorder=2
    )

    ax.scatter(
        x + length,
        y + 35,
        s=7,
        color="#A8FFD5",
        alpha=0.5,
        zorder=2
    )

# ------------------------------------------
# 3. RED SUN WITH GLOW
# ------------------------------------------

SUN_X = 600
SUN_Y = 1020

for radius, alpha in [
    (330, 0.025),
    (280, 0.06),
    (230, 0.12),
    (190, 1.0)
]:

    ax.add_patch(Circle(
        (SUN_X, SUN_Y),
        radius,
        color="#F20D36",
        alpha=alpha,
        zorder=3
    ))

# ------------------------------------------
# 4. SUNLIGHT RAYS
# ------------------------------------------

for angle in np.linspace(0, 2 * np.pi, 28):

    x1 = SUN_X + 205 * np.cos(angle)
    y1 = SUN_Y + 205 * np.sin(angle)

    x2 = SUN_X + 325 * np.cos(angle)
    y2 = SUN_Y + 325 * np.sin(angle)

    ax.plot(
        [x1, x2],
        [y1, y2],
        color="#FF604E",
        alpha=0.15,
        linewidth=2,
        zorder=2
    )

# ------------------------------------------
# 5. MEMORIAL — SEVEN RISING BLADES
# ------------------------------------------

heights = [390, 520, 660, 800, 660, 520, 390]
widths = [65, 75, 85, 95, 85, 75, 65]

for i, (height, width) in enumerate(zip(heights, widths)):

    x = SUN_X + (i - 3) * 65

    blade = Polygon(
        [
            (x - width / 2, 280),
            (x + width / 2, 280),
            (SUN_X + (i - 3) * 25 + 12, 280 + height),
            (SUN_X + (i - 3) * 25 - 12, 280 + height)
        ],
        closed=True,
        facecolor="#07130F",
        edgecolor="#537E68",
        linewidth=1.2,
        alpha=0.95,
        zorder=8 + i
    )

    ax.add_patch(blade)

# ------------------------------------------
# 6. GROUND SILHOUETTE
# ------------------------------------------

ax.add_patch(Polygon(
    [
        (0, 0),
        (0, 300),
        (180, 250),
        (380, 290),
        (600, 245),
        (820, 285),
        (1030, 245),
        (1200, 300),
        (1200, 0)
    ],
    closed=True,
    color="#06110E",
    zorder=18
))

# ------------------------------------------
# 7. STARS AND PARTICLES
# ------------------------------------------

for i in range(100):

    x = np.random.randint(20, W - 20)
    y = np.random.randint(300, H - 100)

    ax.scatter(
        x,
        y,
        s=np.random.uniform(1, 7),
        color="#C7F8D9",
        alpha=np.random.uniform(0.15, 0.65),
        zorder=20
    )

# ==========================================
# 8. POSTER TYPOGRAPHY
# ==========================================

# Country name
ax.text(
    600, 1690,
    "BANGLADESH",
    ha="center",
    va="center",
    color="#C8EAD5",
    fontsize=19,
    fontweight="bold",
    fontfamily="DejaVu Sans",
    zorder=30
)

# Main date
ax.text(
    600, 1545,
    "16",
    ha="center",
    va="center",
    color="#FFFFFF",
    fontsize=105,
    fontweight="bold",
    fontfamily="DejaVu Sans",
    zorder=30
)

# Month
ax.text(
    600, 1400,
    "DECEMBER",
    ha="center",
    va="center",
    color="#FF344B",
    fontsize=42,
    fontweight="bold",
    fontfamily="DejaVu Sans",
    zorder=30
)

# Main title
ax.text(
    600, 1305,
    "VICTORY DAY",
    ha="center",
    va="center",
    color="#FFFFFF",
    fontsize=38,
    fontweight="bold",
    fontfamily="DejaVu Sans",
    zorder=30
)

# Historical year
ax.text(
    600, 1220,
    "1971  —  2026",
    ha="center",
    va="center",
    color="#C9E9D5",
    fontsize=22,
    fontfamily="DejaVu Sans",
    zorder=30
)

# ------------------------------------------
# 9. BOTTOM TYPOGRAPHY
# ------------------------------------------

ax.text(
    600, 120,
    "THE PRICE OF FREEDOM",
    ha="center",
    va="center",
    color="#E5F5EA",
    fontsize=22,
    fontweight="bold",
    fontfamily="DejaVu Sans",
    zorder=30
)

ax.text(
    600, 75,
    "HONOUR THE PAST  •  INSPIRE THE FUTURE",
    ha="center",
    va="center",
    color="#79B998",
    fontsize=12,
    fontfamily="DejaVu Sans",
    zorder=30
)

# ------------------------------------------
# 10. EXPORT POSTER — FULL CANVAS
# ------------------------------------------

os.makedirs("output", exist_ok=True)

plt.savefig(
    "output/victory_poster.png",
    dpi=DPI,
    bbox_inches=None,
    pad_inches=0,
    facecolor="#06110E"
)

plt.close(fig)

print("===================================")
print(" VICTORY POSTER GENERATED!")
print("===================================")
print("File: output/victory_poster.png")
print("Resolution: 2400 x 3600 pixels")
print("DPI: 300")
print("External margins: NONE")
print("Decorative border: REMOVED")
