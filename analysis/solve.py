"""Reproduce the Elite Meridian experiment from the included measurements."""

import json
from datetime import datetime, timedelta, timezone
from math import asin, atan2, cos, degrees, radians, sin, sqrt, tau
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[1] / "data"
ZERO = datetime(1970, 1, 1, tzinfo=timezone.utc)
START = (datetime(1, 1, 1, tzinfo=timezone.utc) - ZERO).total_seconds()
END = (datetime(2101, 1, 1, tzinfo=timezone.utc) - ZERO).total_seconds()
BOUND = 0.5  # Assumed maximum error in each measured longitude, in degrees.


def read(name):
    return json.loads((DATA / (name + ".json")).read_text(encoding="utf-8"))


def seconds(timestamp):
    return (datetime.fromisoformat(timestamp.replace("Z", "+00:00")) - ZERO).total_seconds()


def date(t):
    return (ZERO + timedelta(seconds=round(float(t)))).isoformat()[:19]


def wrap(deg):
    return (deg + 180) % 360 - 180


def equatorial_angle(direction, p, q):
    """Angle in degrees from the journal periapsis axis p towards equatorial q."""
    return degrees(atan2(direction @ q, direction @ p))


def turn(frame, angle):
    p, q, n = frame
    return p*cos(angle) + q*sin(angle), q*cos(angle) - p*sin(angle), n


def tilt(frame, angle):
    p, q, n = frame
    return p, q*cos(angle) - n*sin(angle), n*cos(angle) + q*sin(angle)


def orbital_axes(frame, scan):
    frame = turn(frame, -radians(scan["AscendingNode"]))
    frame = tilt(frame, radians(scan["OrbitalInclination"]))
    return turn(frame, -radians(scan["Periapsis"]))


def orbit(system, body_id, t, *, reference=None):
    """Position relative to body 0 and equatorial axes of the selected body."""
    if body_id == 0:
        return np.zeros(3), np.eye(3)[[0, 2, 1]]
    scan = system[body_id]
    parent = next(iter(scan["Parents"][0].values()))
    centre, frame = orbit(system, parent, t)
    if reference is not None:
        # A circumbinary orbit inherits the inner pair's axes at the barycentre.
        frame = orbital_axes(frame, reference)
    frame = orbital_axes(frame, scan)
    p, q, _ = frame
    turns = (t - seconds(scan["timestamp"])) / scan["OrbitalPeriod"]
    mean = radians(scan["MeanAnomaly"]) + tau*(turns % 1)
    e = scan["Eccentricity"]
    u = mean
    for _ in range(8):
        u -= (u - e*sin(u) - mean) / (1 - e*cos(u))
    offset = scan["SemiMajorAxis"] * ((cos(u)-e)*p + sqrt(1-e*e)*sin(u)*q)
    return centre + offset, tilt(frame, scan["AxialTilt"])


def observed(shot, angles, radius, distance):
    """Local horizontal to body-fixed coordinates, including stellar parallax."""
    if "azimuth" not in angles:
        return angles["latitude"], angles["longitude"]
    b, az, h = map(radians, (shot["Latitude"], angles["azimuth"], angles["elevation"]))
    h += asin((radius + shot["Altitude"]) / distance * cos(h))
    north, east, up = cos(h)*cos(az), cos(h)*sin(az), sin(h)
    lat = degrees(asin(up*sin(b) + north*cos(b)))
    lon = shot["Longitude"] + degrees(atan2(east, up*cos(b) - north*sin(b)))
    return lat, wrap(lon)


def ordered_shots(angles):
    shots = read("screenshots")
    return {k: shots[k] for k in sorted(angles, key=lambda k: shots[k]["timestamp"])}


def reduce_observations(angles):
    scans = read("scans") + read("targets")
    print("Subsolar coordinates in degrees, east positive. Phase measured from periapsis.")
    print(f"{'Body':30s}  measured lat/lon   computed lat/lon at E=0, phi=0   delta lon")
    result = []
    for key, shot in ordered_shots(angles).items():
        system = {s["BodyID"]: s for s in scans if s["StarSystem"] == shot["System"]}
        body = next(s for s in system.values() if s["BodyName"] == shot["Body"])
        t = seconds(shot["timestamp"])
        position, (p, q, axis) = orbit(system, body["BodyID"], t)
        distance = np.linalg.norm(position)
        star = -position / distance
        lat, lon = observed(shot, angles[key], body["Radius"], distance)
        rate = 360 / body["RotationPeriod"]
        lat0 = degrees(asin(star @ axis))
        lon0 = wrap(equatorial_angle(star, p, q) - rate*t)
        delta = wrap(lon - lon0)
        print(f"{shot['Body']:30s} {lat:8.3f} {lon:9.3f}   {lat0:8.3f} {lon0:9.3f}"
              f"                {delta:+9.4f}")
        result.append((rate, lon0, delta))
    return np.array(result).T


def intervals(rate, delta, phi=None, bound=BOUND):
    """Find every time window. With unknown phase, use pairwise differences."""
    if phi is None:
        i, j = np.where(rate[:, None] > rate[None, :])
        rate, delta = rate[i] - rate[j], delta[i] - delta[j]
        bound *= 2
    else:
        delta = delta + phi
    # Each wrap of the fastest constraint supplies one narrow candidate.
    # No slower constraint can change by more than twice the bound across it.
    # Only its nearest wrap at the midpoint can possibly overlap.
    order = np.argsort(-rate)
    fast = order[0]
    turns = np.arange(np.floor(START*rate[fast]/360)-1, np.ceil(END*rate[fast]/360)+2)
    mid = (turns*360 + delta[fast]) / rate[fast]
    low = np.maximum(START, mid - bound/rate[fast])
    high = np.minimum(END, mid + bound/rate[fast])
    for k in order[1:]:
        centres = 360*np.rint((mid*rate[k]-delta[k])/360) + delta[k]
        low = np.maximum(low, (centres-bound)/rate[k])
        high = np.minimum(high, (centres+bound)/rate[k])
        keep = (low <= high) & (low < END)
        mid, low, high = mid[keep], low[keep], high[keep]
    return list(zip(low, high))


def body_means(rate, delta, angles):
    """Average corrections, not longitudes taken at different times."""
    groups = {}
    for i, shot in enumerate(ordered_shots(angles).values()):
        groups.setdefault(shot["Body"], []).append(i)
    means = []
    for indices in groups.values():
        i = indices[0]
        assert np.all(rate[indices] == rate[i])
        offsets = wrap(delta[indices] - delta[i])
        assert np.ptp(offsets) <= 2 * BOUND
        means.append((rate[i], wrap(delta[i] + offsets.mean())))
    return np.array(means).T


def fit(rate, delta, phi=None, *, angles=None):
    """Intersect all exposure bounds, then give each body equal weight."""
    [(lo, hi)] = intervals(rate, delta, phi)
    raw_rate, raw_delta = rate, delta
    if angles is not None:
        rate, delta = body_means(rate, delta, angles)
    centre = (lo + hi) / 2
    if phi is None:
        guess = wrap(rate[0]*centre - delta[0])
        y = wrap(rate*centre - delta - guess)
        design = np.column_stack((rate, -np.ones(len(rate))))
        dt, dphi = np.linalg.lstsq(design, -y, rcond=None)[0]
        phi = wrap(guess + dphi)
    else:
        y = wrap(rate*centre - delta - phi)
        dt = -(rate @ y) / (rate @ rate)
    epoch = centre + dt
    residual = wrap(rate*epoch - phi - delta)
    assert lo <= epoch <= hi and max(abs(wrap(raw_rate*epoch - phi - raw_delta))) <= BOUND
    print(f"phi {phi:+.4f}°   epoch {date(epoch)} UTC ({round(epoch)} s)")
    print(f"  Allowed {date(lo)} through {date(hi)} UTC")
    print("  Longitude errors (model minus observed)", np.round(residual, 4))
    print(f"  RMS {np.mean(residual**2)**0.5:.4f}°")
    return epoch, phi


def altitude(lat, lon, solar_lat, solar_lon):
    b, d, hour = map(radians, (lat, solar_lat, lon - solar_lon))
    return degrees(asin(sin(b)*sin(d) + cos(b)*cos(d)*cos(hour)))


def check_port(epoch, phi):
    """Separate the tilt-sign error from the rotation phase at Ian Bell Institute."""
    site = next(r for r in read("landmarks") if r["Name"] == "Ian Bell Institute")
    shot = read("screenshots")["lyncis-023825"]
    t = seconds(shot["timestamp"])
    system = {s["BodyID"]: s for s in read("scans") if s["StarSystem"] == shot["System"]}
    body = next(s for s in system.values() if s["BodyName"] == shot["Body"])
    v, (p, q, pole) = orbit(system, body["BodyID"], t)
    sun = -v / np.linalg.norm(v)
    lat = degrees(asin(sun @ pole))
    rate = 360 / body["RotationPeriod"]
    lon = wrap(equatorial_angle(sun, p, q) - rate*t)
    corrected = wrap(lon + rate*epoch - phi)
    # Reproduce the original EDNA screenshot with the old zero along -q.
    original = wrap(lon + 90)
    # Reversing all tilt signs reflects the orbital solution across the
    # reference plane. The subsolar latitude changes sign, longitude is unchanged.
    print("\nIan Bell Institute at the cockpit exposure, ignoring terrain")
    for label, b, l in [("Reversed tilts", -lat, original), ("Tilt fix", lat, original),
                        ("Tilt and phase", lat, corrected)]:
        h = altitude(site["Latitude"], site["Longitude"], b, l)
        print(f"  {label:15s}  solar elevation {h:+.2f}°")


def check_epochs(rate, delta, epoch, phi):
    """Compare two calendar hypotheses before and after the second flight."""
    windows = seconds("1601-01-01T00:00:00Z")
    midnight = windows - 14*86400
    print("\nCalendar checks")
    print(f"  FILETIME origin minus fit {timedelta(seconds=round(windows - epoch))}")
    for t in (windows, midnight):
        error = wrap(rate*t - phi - delta)
        # Discard the largest empty arc. The shortest covering arc spans
        # the remaining errors. A common angular shift can centre this arc.
        angles = np.sort(error)
        largest_gap = np.diff(np.r_[angles, angles[0]+360]).max()
        print(f"  {date(t)}  errors with fixed phi", np.round(error, 4))
        print(f"  Best achievable maximum error with free phi {(360-largest_gap)/2:.4f}°")


def check_predictions(rate, epoch, phi):
    """Use the original five-body solution before adding any follow-up data."""
    midnight = seconds("1600-12-18T00:00:00Z")
    print(f"  Chuntal 2 share of squared rates {rate[-1]**2 / (rate @ rate):.4%}")
    print("\nPredictions for new targets, separate from the fit")
    print("  Body                         fitted shift   midnight shift   gap    seconds at 0.5°")
    targets = read("targets")
    for body in targets:
        speed = 360 / body["RotationPeriod"]
        fitted = wrap(speed*round(epoch) - phi)
        trial = wrap(speed*midnight - phi)
        print(f"  {body['BodyName']:29s} {fitted:+10.4f}° {trial:+14.4f}°"
              f" {wrap(fitted-trial):+7.3f}° {BOUND/abs(speed):10.2f}")

    planned = np.array([360 / body["RotationPeriod"] for body in targets])
    print("  Timing standard deviation if independent errors have SD 0.1° and phi is fixed")
    for rates in (rate, np.r_[rate, planned]):
        print(f"  {len(rates)} bodies   {0.1/np.linalg.norm(rates):.2f} s")
    print("\nSecond flight, tested against the original whole-second prediction")
    new = read("followup")
    r, base, delta = reduce_observations(new)
    pred = wrap(base + r*round(epoch) - phi)
    error = wrap(base + delta - pred)
    print("Exposure     predicted     observed     obs - pred   shift     obs - midnight")
    for i, key in enumerate(ordered_shots(new)):
        print(f"{key:11s} {pred[i]:10.4f}°  {wrap(base[i]+delta[i]):10.4f}°"
              f" {error[i]:+10.4f}° {error[i]/r[i]:+8.2f} s"
              f" {wrap(delta[i]-r[i]*midnight+phi):+10.4f}°")
    assert np.max(np.abs(error)) <= BOUND


def check_binary(dataset, epoch, phi):
    """Test two sight lines on a new world without fitting another clock."""
    data = read(dataset)
    system = {s["BodyID"]: s for s in data["scans"]}
    by_name = {s["BodyName"]: s for s in system.values()}
    body, = (s for s in system.values() if "PlanetClass" in s)
    print(f"\n{body['BodyName']}, seven-world clock held at {date(epoch)} UTC, {phi:+g}°")
    reference = None
    if body["Parents"][0] == {"Null": 0}:
        # Star A (ID 1) defines the inner orbit and is the arrival star here.
        reference = system[1]
        t = seconds(body["timestamp"])
        arrival, _ = orbit(system, reference["BodyID"], t)
        print(f"  Scan distance to A {body['DistanceFromArrivalLS']:.6f} ls")
        for label, axes in (("A's orbital axes", reference), ("Root axes", None)):
            position, _ = orbit(system, body["BodyID"], t, reference=axes)
            print(f"    {label}: {np.linalg.norm(arrival - position)/299792458:.6f} ls")
    for key, shot in ordered_shots(data["observations"]).items():
        sight = data["observations"][key]
        assert shot["Body"] == body["BodyName"]
        target = by_name[sight["target"]]
        t = seconds(shot["timestamp"])
        planet, (p, q, pole) = orbit(system, body["BodyID"], t, reference=reference)
        star, _ = orbit(system, target["BodyID"], t)
        ray = star - planet
        distance = np.linalg.norm(ray)
        measured = observed(shot, sight, body["Radius"], distance)
        spin = 360 * ((t - epoch) % body["RotationPeriod"]) / body["RotationPeriod"] + phi
        lat = degrees(asin(ray @ pole / distance))
        lon = wrap(equatorial_angle(ray, p, q) - spin)

        # Predict the direction at the ship, including its offset from the centre.
        b, angle = radians(shot["Latitude"]), radians(shot["Longitude"] + spin)
        radial = p*cos(angle) + q*sin(angle)
        east = -p*sin(angle) + q*cos(angle)
        north = pole*cos(b) - radial*sin(b)
        up = radial*cos(b) + pole*sin(b)
        ray -= (body["Radius"] + shot["Altitude"]) * up
        az = degrees(atan2(ray @ east, ray @ north)) % 360
        h = degrees(asin(ray @ up / np.linalg.norm(ray)))
        # Great-circle separation of the two directions on the local sky.
        da, dh = radians(az - sight["azimuth"]), radians(h - sight["elevation"])
        hav = sin(dh/2)**2 + cos(radians(h))*cos(radians(sight["elevation"]))*sin(da/2)**2
        error = degrees(2*asin(sqrt(hav)))
        print(f"  {sight['target']} at {shot['timestamp']}, range {np.linalg.norm(ray)/299792458:.4f} ls")
        print(f"    HUD az/el {sight['azimuth']:.5f} {sight['elevation']:+.5f}°"
              f"   model {az:.5f} {h:+.5f}°   sky error {error:.5f}°")
        print(f"    Measured lat/lon {measured[0]:+.5f} {measured[1]:+.5f}°"
              f"   model {lat:+.5f} {lon:+.5f}°   longitude error {wrap(measured[1]-lon):+.5f}°")
        if body["TidalLock"]:
            extra_turns = (t - epoch) * (1/body["OrbitalPeriod"] - 1/body["RotationPeriod"])
            print(f"    Spin angle change using OrbitalPeriod instead: {360*extra_turns:+.3f}°")
        assert abs(wrap(measured[1] - lon)) <= BOUND


def main():
    rate, base, delta = reduce_observations(read("observations"))
    # Rounded field corrections used to plan the HIP test, rebased to p.
    first = np.array([-127.543, 147.845, 53.580])
    assert max(abs(first - delta[:3])) < 0.005
    print("\nBefore HIP 25880 2 e")
    print("  Free-phase windows", len(intervals(rate[:3], first)))
    for phi in (-90, 0):
        [(lo, hi)] = intervals(rate[:3], first, phi)
        t = (lo + hi) / 2
        pred = wrap(base[3] + rate[3]*t - phi)
        print(f"  phi {phi}° at {date(t)} gives {pred:+.3f}° on HIP 25880 2 e")
    print("\nBefore Chuntal 2")
    for phi in (None, 0):
        [(lo, hi)] = intervals(rate[:4], np.r_[first, delta[3]], phi)
        print(f"  phi {phi}  {date(lo)} to {date(hi)}")
    for time in ("00:00", "00:30"):
        t = seconds("1600-12-18T" + time + ":00Z")
        print(f"  {time} and phi 0° give {wrap(base[4]+rate[4]*t):+.3f}° on Chuntal 2")
    print("\nAll five, using the readings without intermediate rounding")
    fit(rate, delta)
    epoch, phi = fit(rate, delta, 0)
    print("  Predicted longitudes", np.round(wrap(base + rate*epoch - phi), 4))
    check_epochs(rate, delta, epoch, phi)
    check_predictions(rate, epoch, phi)
    print("\nWindows from the four HUD measurements alone")
    for phi in (None, 0):
        print(f"  phi {phi}   {len(intervals(rate[1:], delta[1:], phi))}")
    print("\nNumber of free-phase windows by assumed longitude error")
    for bound in (0.25, 0.5, 1.0, 2.0):
        print(f"  ±{bound:.2f}°  {len(intervals(rate, delta, bound=bound))}")

    print("\nAll seven bodies, nine longitude constraints")
    angles = read("observations") | read("followup")
    rate, base, delta = reduce_observations(angles)
    fit(rate, delta, angles=angles)
    epoch, phi = fit(rate, delta, 0, angles=angles)
    print("  Predicted longitudes", np.round(wrap(base + rate*epoch - phi), 4))
    print("\nEight HUD frames alone, omitting the Lyncis moon")
    hud = {k: v for k, v in angles.items() if "azimuth" in v}
    fit(rate[1:], delta[1:], angles=hud)
    fit(rate[1:], delta[1:], 0, angles=hud)
    print("\nSeven-body diagnostics")
    means, offsets = body_means(rate, delta, angles)
    print("  Mean corrections", np.round(offsets, 5))
    print("  Timing weights (%)", np.round(100*means**2 / (means @ means), 3))
    print(f"  Clock response to shared +0.1° bias {0.1*means.sum()/(means @ means):.2f} s")
    check_port(epoch, phi)
    check_epochs(rate, delta, epoch, phi)
    for dataset in ("suchi", "col285"):
        check_binary(dataset, round(epoch), phi)


if __name__ == "__main__":
    main()
