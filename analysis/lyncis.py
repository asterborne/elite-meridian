"""Reconstruct the five Lyncis cockpit views. Run from the project root.

Requires Python 3, NumPy, SciPy and Pillow. Pixel windows refer to the full
2560 × 1440 images. No catalogue or network access is needed.
"""

import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation

ROOT = Path(__file__).resolve().parents[1]
# Exposure times and rough pixel positions for isolating the target circles.
SEEDS = [
    ("023820", 1210, 702),
    ("023825", 1292, 634),
    ("023831", 1157, 1018),
    ("023835", 1296, 999),
    ("023842", 1372, 961),
]
LANDMARKS = json.loads((ROOT / "data/landmarks.json").read_text())
SITES = [(stamp, site["Name"], site["Latitude"], site["Longitude"], x, y)
         for (stamp, x, y), site in zip(SEEDS, LANDMARKS, strict=True)]
ORIGIN = np.array([1279.5, 719.5])
# Exclude the canopy strut and the extreme ends of the terminator.
ROWS = np.r_[328:491, 575:949]


def unit(lat, lon):
    a, b = np.radians([lat, lon])
    return np.array([np.cos(a)*np.cos(b), np.cos(a)*np.sin(b), np.sin(a)])


def circle(x, y, seed, widths):
    """Robust circle fit with progressively narrower bands to reject HUD clutter."""
    def error(p):
        return np.hypot(x - p[0], y - p[1]) - p[2]

    p = seed
    for width in widths:
        take = np.abs(error(p)) < width
        p = least_squares(lambda v: error(v)[take], p, loss="soft_l1").x
    return p


def reticle(rgb, x, y, dashed):
    # The dashed ring behind the horizon is dimmer.
    r, g, b = rgb[y-76:y+76, x-76:x+76].astype(float).transpose(2, 0, 1)
    dy, dx = np.where((r-b > (60 if dashed else 120)) & (g > (50 if dashed else 85)))
    return circle(dx+x-76, dy+y-76, (x, y, 57.5), [4.5, 2.8, 2])[:2]


def limb(green, index):
    # Sample the lit edge along radial spokes. Ignore the canopy strut.
    t = np.radians(np.r_[-87:-25:0.25, -12:63:0.25])[:, None]
    r = np.arange(310, 425, 0.2)
    x = 1186 + r*np.cos(t)
    y = 654 + r*np.sin(t)
    samples = map_coordinates(green, [y, x], order=1)
    contrast = samples[:, :-10] - samples[:, 10:]
    ok = np.where(contrast.max(axis=1) > 10)[0]
    peak = contrast[ok].argmax(axis=1) + 5
    return circle(x[ok, peak], y[ok, peak], (1186, 654, 367+index*5),
                  [np.inf, 7, 3, 2])


def centres(f, circles):
    # A nearly on-axis sphere of unit radius and apparent radius r is at
    # z ≈ sqrt(1+(f/r)^2). Correct the offset of its silhouette centre.
    z = np.sqrt(1 + (f/circles[:, 2])**2)
    xy = (circles[:, :2] - ORIGIN)/f * (z - 1/z)[:, None]
    return np.column_stack([xy, z])


def fit(sites, circles, markers):
    # Camera x right, y down, z forward. Common attitude and focal length,
    # separate distance and centre for each exposure while the ship drifts.
    def residual(p):
        f = p[3]
        q = centres(f, circles) + Rotation.from_rotvec(p[:3]).apply(sites)
        return (ORIGIN + f*q[:, :2]/q[:, 2, None] - markers).ravel()

    fits = [least_squares(residual, [*rot.as_rotvec(), 1200],
                          bounds=([-10]*3 + [650], [10]*3 + [3000]))
            for rot in Rotation.random(20, random_state=17)]
    best = min(fits, key=lambda fit: fit.cost)
    return (Rotation.from_rotvec(best.x[:3]), best.x[3],
            np.linalg.norm(best.fun.reshape(-1, 2), axis=1))


def surface(profile, threshold, centre, f):
    # First dark-to-light crossing in each row, then the nearer intersection
    # of each viewing ray with the sphere.
    ok = profile.max(axis=1) > threshold
    x = 940 + np.argmax(profile[ok] > threshold, axis=1)
    xy = np.column_stack([x, ROWS[ok]])
    ray = np.column_stack([(xy-ORIGIN)/f, np.ones(len(x))])
    ray /= np.linalg.norm(ray, axis=1)[:, None]
    t = ray @ centre
    disc = t*t - centre@centre + 1
    return ray[disc >= 0]*(t[disc >= 0] - np.sqrt(disc[disc >= 0]))[:, None] - centre


def subsolar(points, rotation):
    # A great circle lies in a plane through the centre. Iteratively discard
    # outliers, then select the normal towards the illuminated right limb.
    for i in range(6):
        normal = np.linalg.svd(points, full_matrices=False)[2][-1]
        if i < 5:
            distance = np.degrees(points @ normal)
            points = points[np.abs(distance) < max(1.7, 1.3*np.std(distance))]
    if normal[0] < 0:
        normal *= -1
    x, y, z = rotation.inv().apply(normal)
    return np.degrees([np.arcsin(z), np.arctan2(y, x)])


def reconstruct():
    markers, circles, profiles, sites = [], [], [], []
    for i, (stamp, name, lat, lon, x, y) in enumerate(SITES):
        path = ROOT / "images/original" / f"lyncis-{stamp}.webp"
        with Image.open(path) as image:
            rgb = np.asarray(image.convert("RGB"))
        green = rgb[:, :, 1].astype(float)
        sites.append(unit(lat, lon))
        markers.append(reticle(rgb, x, y, i == 4))
        circles.append(limb(green, i))
        profiles.append(gaussian_filter(green[300:960, 900:1250], 3)[ROWS-300, 40:320])

    circles = np.array(circles)
    rotation, focal, errors = fit(sites, circles, markers)
    centres_xyz = centres(focal, circles)
    normals = rotation.apply(sites)
    hidden = ((centres_xyz + normals)*normals).sum(axis=1) > 0
    print(f"Focal length {focal:.2f} px")
    print("UTC      ring x    ring y   limb x    limb y    radius   error   hidden")
    for i, (stamp, *_) in enumerate(SITES):
        row = [*markers[i], *circles[i], errors[i]]
        print(stamp, " ".join(f"{n:8.2f}" for n in row), hidden[i])
    results = {}
    for cutoff in (1, 2, 4, 8):
        cloud = np.vstack([surface(g, cutoff, c, focal)
                           for g, c in zip(profiles, centres_xyz)])
        lat, lon = subsolar(cloud, rotation)
        results[cutoff] = {"latitude": float(lat), "longitude": float(lon)}
        print(f"Green > {cutoff}/255    subsolar {lat:+.2f}°, {lon:+.2f}°")
    return results


if __name__ == "__main__":
    reconstruct()
