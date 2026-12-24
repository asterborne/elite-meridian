"""Repeat the photometry and angular measurements on the published images."""

from hud import FIRST_TICKS, measure
from lyncis import reconstruct
from solve import fit, read, reduce_observations

if __name__ == "__main__":
    lyncis = reconstruct()
    print("\nExposure       centre    x [px]   y [px]     az [°]      h [°]")
    angles = {key: measure(key) for key in FIRST_TICKS}
    first = read("observations")
    original = first | read("followup")
    for key, picks in angles.items():
        choice = picks["centre" if key.startswith("oisi") else "ring"]
        for field in choice:
            assert abs(choice[field] - original[key][field]) < 0.0001

    for source, point in [("Original", original["lyncis-023831"]),
                          ("Green > 2/255", lyncis[2])]:
        for method in ("centre", "ring"):
            print(f"\nLyncis {source}, HUD {method}")
            sample = {"lyncis-023831": point}
            sample.update({key: values[method] for key, values in angles.items()})
            for keys in (first, original):
                group = {key: sample[key] for key in keys}
                rates, _, delta = reduce_observations(group)
                fit(rates, delta, angles=group)
                fit(rates, delta, 90, angles=group)
