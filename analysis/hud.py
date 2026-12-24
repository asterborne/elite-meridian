"""Measure the targeted star in each original high-resolution HUD frame."""

from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parents[1]
# Labels of the first pitch and compass ticks, read from each scale.
# Pitch decreases down the image. Compass headings unwrap through north.
FIRST_TICKS = {
    "oisi-2a": (-20, 120),
    "oisi-3a": (-27, 350),
    "hip-25880-2e": (-15, 100),
    "chuntal-2": (-23, 282),
    "wjr-5-1": (-63, 60),
    "wjr-5-2": (-14, 100),
    "wjr-4-1": (-16, 74),
    "wjr-4-2": (-15, 268),
    "suchi-a": (-36, 6),
    "suchi-b": (-26, 76),
    "col285-a": (-13, 228),
    "col285-b": (-15, 208),
}


def orange(image, box):
    rgb = np.asarray(image.crop(box), dtype=float)
    return np.clip(rgb[:, :, 0] - rgb[:, :, 2] - 60, 0, 180)


def ticks(image, box, axis):
    """Brightness-weighted positions of separate tick marks on a HUD scale."""
    profile = orange(image, box).sum(axis=axis)
    labels, count = ndimage.label(profile > 100)
    positions = ndimage.center_of_mass(profile, labels, np.arange(1, count+1))
    return np.array(positions).ravel() + box[axis]


def centre(image, radius, widths):
    y, x = np.where(orange(image, (4860, 2620, 5380, 3140)) > 15)
    x, y = x + 4860, y + 2620
    p = (5120, 2880, radius)

    def error(v):
        return np.hypot(x - v[0], y - v[1]) - v[2]

    for width in widths:
        take = np.abs(error(p)) < width
        p = least_squares(lambda v: error(v)[take], p, loss="soft_l1").x
    return p[:2]


def measure(key):
    first_pitch, first_heading = FIRST_TICKS[key]
    with Image.open(ROOT / "images/original" / f"{key}.webp") as image:
        assert image.size == (10240, 5760)
        left = ticks(image, (4340, 2020, 4450, 3570), 1)
        right = ticks(image, (5770, 2020, 5890, 3570), 1)
        compass = ticks(image, (4400, 1794, 5840, 1895), 0)
        ring = centre(image, 227, (13, 9, 7))
        dot = (5119.5, 2879.5)
    # The left rail of the second reading on planet 5 includes a small
    # orange patch between the first two ticks (at y = 2166 px).
    if key == "wjr-5-2":
        assert abs(left[1] - 2166) < 1
        left = np.delete(left, 1)
    # Only use paired ticks. One rail can extend farther down the frame.
    count = min(len(left), len(right))
    pitch = (left[:count] + right[:count]) / 2
    assert np.all(np.abs(np.diff(pitch) - 90) < 12)
    assert np.all(np.abs(np.diff(compass) - 160) < 8)
    vertical = np.polyfit(pitch, first_pitch - np.arange(count), 1)
    horizontal = np.polyfit(compass, first_heading + 2*np.arange(len(compass)), 1)
    readings = {}
    for label, (x, y) in [("centre", dot), ("ring", ring)]:
        az = np.polyval(horizontal, x) % 360
        h = np.polyval(vertical, y)
        readings[label] = {"azimuth": float(az), "elevation": float(h)}
        print(f"{key:14s} {label:6s}  {x:8.2f} {y:8.2f}  {az:10.5f} {h:10.5f}")
    return readings


if __name__ == "__main__":
    print("Exposure       centre    x [px]   y [px]     az [°]      h [°]")
    for key in FIRST_TICKS:
        measure(key)
