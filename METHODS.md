# Elite Meridian · Methods and image archive

[Read the paper](README.md) · [Calculation](analysis/solve.py) · [Image checks](analysis/recheck.py) · [Checksums](data/SHA256SUMS)

All times of observation are UTC on 24 December 2026 unless specified. Each preview opens its original image. The originals preserve the files supplied for this study. The WebP previews are scaled copies. We measured the full-resolution images.

## The original symptom

[![Original EDNA Orrery showing the orange port marker in darkness](images/web/edna-orrery.webp)](images/original/edna-orrery.png)

*E.D.N.A. diagnostic rendering at 02:52:19, with Ian Bell Institute in orange. Compare the [in-flight view at 02:38:25](images/original/lyncis-023825.webp). The two views have different camera orientations. The observable is daylight at the port.*

The views are 13 minutes and 54 seconds apart. The moon itself turns only 0.022° in that time. The direction to the star also changes as the moon and its parent move. For the numerical comparison we evaluate all three models at the **same** cockpit exposure time.

| Geometry at Ian Bell Institute | Solar elevation above a level horizon |
|---|---:|
| Original tilt signs and original EDNA rotation | −26.79° |
| Corrected tilt signs and original EDNA rotation | +9.21° |
| Corrected tilt signs and fitted rotation clock | +28.40° |

The first two rows reproduce the old Orrery’s choice of zero at the Unix epoch. With the tilt fixed, that model put the subsolar point at +137.44° longitude at 02:38:31. We measured −80.1°, a difference of +142.46° after wrapping. The [periapsis-based baseline](#the-orbital-reference-frame) used for the rest of the paper gives +47.44° at the same time. Both calculations lead to the same final position once calibrated.

These are calculated values, ignoring local terrain. The image confirms which side of the terminator the port occupied. The exact elevation follows from the model. The [port portrait](images/original/ian-bell-institute.webp) was taken at 22:25:33 on 20 December and plays no role in the fit.

## The Lyncis measurement

At 02:38:25 the port was selected on **Lyncis Sector KM-W c1-10 5 a**. To put the moon’s coordinate grid on the image we need several reference directions. Kayahr cycled through five ground targets from the same cockpit. Historical [ApproachSettlement excerpts](data/landmarks.json) give their positions. The measured coordinates remain usable if a site is later renamed or removed.

| 02:38:20 · Iyer’s Farm | 02:38:25 · Ian Bell Institute |
|:---:|:---:|
| [![Iyer’s Farm selected](images/web/lyncis-023820.webp)](images/original/lyncis-023820.webp) | [![Ian Bell Institute selected](images/web/lyncis-023825.webp)](images/original/lyncis-023825.webp) |
| **02:38:31 · Croft Metallurgic Site** | **02:38:35 · Kay Industrial Enterprise** |
| [![Croft Metallurgic Site selected](images/web/lyncis-023831.webp)](images/original/lyncis-023831.webp) | [![Kay Industrial Enterprise selected](images/web/lyncis-023835.webp)](images/original/lyncis-023835.webp) |

[![Medina’s Creations marked by a dashed circle behind the horizon](images/web/lyncis-023842.webp)](images/original/lyncis-023842.webp)

*02:38:42 · Medina’s Creations. The dashed circle provided a check on which side of the visible horizon the site occupied.*

### Reconstructing the moving view

The [reconstruction](analysis/lyncis.py) uses a unit sphere and a pinhole camera. Pixel coordinates start at the centre of the upper-left pixel and increase rightwards and downwards. We fitted circles to orange target arcs and measured the bright outside edge of the disc along radial lines. The game places the marker at the centre of the targeting circle, even on the far side.

| Target | Latitude | Longitude | Ring centre in pixels | Disc radius in pixels | Fit error in pixels |
|---|---:|---:|---:|---:|---:|
| Iyer’s Farm | +82.892815° | −165.666946° | 1209.35, 702.28 | 365.44 | 0.42 |
| Ian Bell Institute | +79.635040° | −74.385559° | 1291.91, 634.05 | 369.35 | 0.41 |
| Croft Metallurgic Site | +22.125053° | −175.739517° | 1158.10, 1021.96 | 374.04 | 0.55 |
| Kay Industrial Enterprise | +29.144075° | −154.056488° | 1296.55, 999.64 | 377.85 | 1.16 |
| Medina’s Creations | −3.100662° | −139.441544° | 1371.66, 964.45 | 382.36 | 0.77 |

We assumed a common camera orientation over 22 seconds, with a separate centre and distance for each exposure. For a disc near the optical axis, its distance along the camera axis in moon radii is approximately `sqrt(1 + (f/r)²)`, where `f` is focal length in pixels and `r` is the fitted radius. Solving for orientation and focal length gave **1,275 pixels**. Only the last target projected behind the horizon. The errors in the table measure fit to the same five targets.

We then traced the transition from dark ground to lit ground, excluding the canopy strut. A ray through each edge pixel intersects the near surface of the fitted sphere. On an ideal globe, these surface points trace a great circle whose plane passes through the centre. Its normal on the lit side points at the star. Rotating that vector into the moon’s coordinate grid gives the subsolar point.

The field estimate was **+18.0°, −80.1°**, assigned to the middle exposure. One source of uncertainty is the choice of where twilight ends. In a separate pixel reduction we blurred the green channel with a Gaussian of width σ = 3 pixels and varied the brightness threshold.

| First crossing above | Solar latitude | Solar longitude |
|---:|---:|---:|
| 1 / 255 | +18.14° | −80.50° |
| 2 / 255 | +17.67° | −80.21° |
| 4 / 255 | +17.11° | −80.20° |
| 8 / 255 | +16.33° | −80.11° |

Local relief, scattered light and the approximation of a sharp terminator affect this measurement. Longitude is less sensitive to the threshold here. Only longitude enters the clock fit. We retain the original reading to reproduce the prediction sequence and repeat the calculation with the second row as a check.

## Reading the twelve HUD frames

We used eight HUD frames for the [single-star investigation](README.md#flight-log) and two each for [Suchi A 1](README.md#suchi) and [Col 285 Sector XA-E c12-20 AB 2](README.md#col285). In [hud.py](analysis/hud.py) we isolate orange pixels, find the centres of tick marks on both pitch ladders, average matched left and right marks and fit degrees against vertical pixel position. A second fit maps horizontal pixels to compass headings. The compass ticks span two degrees and the pitch ticks one. The Oisi 3 a heading scale passes through north, so the sequence continues from 358° to 360° and 362°.

| Frame | First pitch tick | First compass tick | Target ring centre in pixels | Reading used in flight |
|---|---:|---:|---:|---|
| Oisi 2 a | −20° | 120° | 5118.67, 2881.66 | Frame centre |
| Oisi 3 a | −27° | 350° | 5116.85, 2879.05 | Frame centre |
| HIP 25880 2 e | −15° | 100° | 5114.24, 2879.33 | Target ring |
| Chuntal 2 | −23° | 282° | 5115.22, 2880.95 | Target ring |
| WJ-R planet 5 · first | −63° | 60° | 5117.99, 2883.39 | Target ring |
| WJ-R planet 5 · second | −14° | 100° | 5113.57, 2875.17 | Target ring |
| WJ-R planet 4 · first | −16° | 74° | 5116.38, 2880.76 | Target ring |
| WJ-R planet 4 · second | −15° | 268° | 5119.28, 2884.46 | Target ring |
| Suchi A 1 · target A | −36° | 6° | 5114.53, 2877.35 | Target ring |
| Suchi A 1 · target B | −26° | 76° | 5111.97, 2880.41 | Target ring |
| Col 285 AB 2 · target A | −13° | 228° | 5117.75, 2883.75 | Target ring |
| Col 285 AB 2 · target B | −15° | 208° | 5113.48, 2876.99 | Target ring |

The first two readings used the centred sight at (5119.5, 2879.5) as a proxy for the target direction. For the remaining ten we fitted the dashed target ring directly. On the second view of planet 5, a patch of orange at y = 2166 px falls between the first two ticks at 2105 and 2195 px. We excluded this extra detection before pairing the scales. We repeat the clock fit using each sighting method consistently across the eight single-star images. This procedure assumes a nearly level ship with the target close to the sight. It is specific to these frames.

### Which clock dates a screenshot?

We take the UTC `timestamp` from the journal’s [Screenshot event](data/screenshots.json) for each exposure. We compared it with the clock visible at the top right of the cockpit and the time encoded in the original BMP name. The WebP metadata preserves both the journal time in `CreateDate` and the BMP name in `PreservedFileName`. Conversion time and filesystem timestamps play no role.

| Exposure | Journal UTC | Cockpit clock | BMP name |
|---|---:|---:|---:|
| Oisi 2 a | 03:31:09 | 03:31:09 | 03:31:10 |
| Oisi 3 a | 03:38:51 | 03:38:51 | 03:38:52 |
| HIP 25880 2 e | 03:46:22 | 03:46:22 | 03:46:23 |
| Chuntal 2 | 03:54:09 | 03:54:09 | 03:54:10 |
| WJ-R planet 5 · first | 04:53:28 | 04:53:28 | 04:53:29 |
| WJ-R planet 5 · second | 04:58:20 | 04:58:20 | 04:58:22 |
| WJ-R planet 4 · first | 05:03:48 | 05:03:48 | 05:03:49 |
| WJ-R planet 4 · second | 05:10:36 | 05:10:36 | 05:10:37 |
| Suchi A 1 · target A | 06:16:07 | 06:16:07 | 06:16:08 |
| Suchi A 1 · target B | 06:16:24 | 06:16:24 | 06:16:26 |
| Col 285 AB 2 · target A | 06:29:29 | 06:29:29 | 06:29:30 |
| Col 285 AB 2 · target B | 06:29:49 | 06:29:49 | 06:29:50 |

All twelve cockpit readings match the journal to the displayed second. The five earlier orbital frames used a numbered BMP name without a time. Four cockpit clocks agree with the journal, including the central exposure at 02:38:31. The last clock reads 02:38:41 against 02:38:42 in the journal. That frame helps recover the geometry. The rotation calculation uses the middle exposure.

## From the HUD to the globe

Let `b, L` be the observer’s latitude and east longitude. Measure azimuth `A` clockwise from true north and elevation `h` above the local horizontal. All trigonometric functions below take radians. Convert angles back to degrees for the tables.

At height `H` above a body of radius `R`, the ship sees the star from a slightly different angle than an observer at the centre. For a centre-to-star distance `D`, the triangle formed by the ship, centre and star gives a small correction. It is below 0.001° in the eight single-star images and in both images from Col 285 Sector XA-E c12-20. In Suchi it reaches 0.026° for the nearby red dwarf.

```text
h′    = h + asin((R + H) / D × cos(h))
north = cos(h′) × cos(A)
east  = cos(h′) × sin(A)
up    = sin(h′)

solar latitude  = asin(up × sin(b) + north × cos(b))
solar longitude = L + atan2(east, up × cos(b) − north × sin(b))
```

Wrap the resulting longitude into [−180°, +180°). For the HIP shot the corrected elevation is −23.20491°. The latitude and longitude of the ship are −30.011564° and −160.150131°. The calculation puts the star overhead at −1.506°, −42.092°.

The reverse calculation checks daylight for any given surface location. If `B, Λ` are the subsolar latitude and longitude, the predicted elevation above the ideal local horizon is

```text
asin(sin(b) × sin(B) + cos(b) × cos(B) × cos(L − Λ))
```

## The orbital reference frame

The nine [original Scan excerpts](data/scans.json) and two [follow-up scans](data/targets.json) cover the seven calibration worlds and every intervening parent planet. In these systems the star occupies the origin with body ID zero. In [Suchi](data/suchi.json) and [Col 285 Sector XA-E c12-20](data/col285.json) the origin is the centre of mass of the binary. The [circumbinary test](#the-circumbinary-test) describes how we orient the wider orbit around that centre. We follow the first entry in `Parents` recursively. Every orbit uses its own `Scan.timestamp` as the epoch of `MeanAnomaly`. The clock we are measuring controls the spin of the surface only.

Let the reference frame have unit vectors `p = (1,0,0)`, `q = (0,0,1)` and `n = (0,1,0)`. In this convention `p × q = −n`. Reversing the sign of the tilt at every level reflects the orbital solution in the initial plane and reverses the predicted subsolar latitude. That gives the diagnostic test at the start of this supplement.

For clarity, these are the two operations in [solve.py](analysis/solve.py). Each line uses the input vectors on the right, with `c = cos(angle)` and `s = sin(angle)`.

```text
turn(p, q, n) = (c p + s q, c q − s p, n)
tilt(p, q, n) = (p, c q − s n, c n + s q)
```

Starting in the parent’s equatorial frame, turn by `−AscendingNode`, tilt by `OrbitalInclination`, then turn by `−Periapsis`. Convert these three angles from degrees first. The resulting orbital axis **p** points from the orbit’s focus towards periapsis. The orbital **q** points along the direction of motion there.

The journal reports `Eccentricity = 0` for Lyncis 5 a and both Oisi moons. A circle has no unique closest point. Use the recorded `Periapsis` even in this case. It fixes the direction **p** that corresponds to zero mean anomaly. For example, Oisi 2 a has `Periapsis = 253.677423°`.

Tilt the orbital frame once more through `AxialTilt`, which the journal supplies in radians. This gives the body’s equatorial frame. The tilt leaves **p** unchanged and rotates **q** and **n**. A moon inherits its parent’s equatorial frame before applying its own orbital rotations. The parent’s daily spin never enters the moon’s orbit.

Propagate the mean anomaly `M` from the scan time `t₀` to the exposure `t`. Given eccentricity `e` and semi-major axis `a`, solve Kepler’s equation for the eccentric anomaly `u` by Newton iteration. Use the orbital axes, before the final axial tilt, for the displacement.

```text
M = MeanAnomaly × π / 180 + 2π × (t − t₀) / OrbitalPeriod
u − e sin(u) = M
position = parent position + a × ((cos(u) − e) p + sqrt(1 − e²) sin(u) q)
```

The star direction `s` is the unit vector along `star position − body position`. For a star at the origin this reduces to the negative of the body position divided by its length. Now use the **equatorial** axes of the observed body. Here `deg` converts a radian angle to degrees and the dot indicates a scalar product.

```text
solar latitude     = deg(asin(s · n))
star angle         = deg(atan2(s · q, s · p))
baseline longitude = wrap(star angle − 360° × t / RotationPeriod)
```

The baseline places longitude zero along **p** at Unix time zero. For any trial epoch `E` and phase `φ`, calculate the meridian and the subsolar longitude directly in degrees.

```text
meridian angle  = (360° × (t − E) / RotationPeriod + φ) modulo 360°
solar longitude = wrap(star angle − meridian angle)
```

At `t = E` with `φ = 0°` the equator’s intersection with the prime meridian lies along **p**. A positive angle turns it towards the equatorial **q**. The body can be anywhere on its orbit at `E`. Use `Scan.timestamp` to advance the orbit and `E` to advance the spin.

**A note on EDNA’s axes.** The original Orrery measured angles from **−q** towards **p**. Its fitted +90° is the same direction as 0° here. To convert the original calculation, subtract 90° from both the star angle and the meridian angle. Their difference, the solar longitude, stays the same. The change of zero also shifts the uncalibrated 1970 baseline by −90° and the corresponding corrections by +90°, each wrapped to one turn. The tilt sign in the [original diagnostic](#the-original-symptom) was a separate error.

## Finding all the time windows

Let `dᵢ` be the observed solar longitude minus the baseline, wrapped to [−180°, +180°). Let `fᵢ = 360° / Pᵢ` be the rotation rate in degrees per second. We require

```text
|wrap(fᵢ E − φ − dᵢ)| ≤ ε   for each observation
```

With a fixed angle, each possible integer turn `k` gives a short allowed interval centred on `(dᵢ + φ + 360° k) / fᵢ` with half-width `ε / fᵢ`. We enumerate these intervals for the fastest rate and intersect each one with the nearest allowed interval for every other rate. No slower rate can travel far enough within this narrow interval to reach another full turn.

With the angle free, subtract each pair of equations. The unknown angle cancels. Test all positive rate differences `fᵢ − fⱼ` against `dᵢ − dⱼ` with tolerance `2ε`. For these small tolerances, all acceptable angles lie on a short arc of the circle. Pairwise overlap then guarantees a shared angle. We searched from the start of year 1 to the start of 2101, excluding the upper endpoint. We used continuous Unix seconds and Gregorian calendar arithmetic without leap seconds. The year 1600 is a way of labelling a negative time offset.

When two observations share a rotation rate, we first require their wrapped corrections to agree within `2ε`. Their mutual constraint then holds at every time. Once a single interval remains, unwrap the residuals around the midpoint. For each world average its corrections `dᵢ` on their short arc. This accounts for the time between exposures. Minimise the sum of squared residuals of the resulting body means, giving each world equal weight. For a fixed angle there is one unknown, `E`. Allowing the angle to float adds a constant column to the fit. The script verifies that the fitted parameters satisfy every individual bound. RMS is the square root of the mean of the squared errors of the body means.

### Flight sequence and predictions

We preserved the rounding of the working corrections used to select HIP 25880 2 e. Expressed relative to the periapsis baseline, they were −127.543°, +147.845° and +53.580° for Lyncis, Oisi 2 a and Oisi 3 a. They agree with the recomputed values to within 0.003°. We used the **midpoint** of each surviving fixed-angle interval to predict the fourth reading. The perpendicular trial (`φ = −90°`) gave 25 June 0066 at 07:30:25. The aligned trial (`φ = 0°`) gave 18 December 1600 at 00:35:18. This explains why the successful prediction differs slightly from the final fit.

| Input available at the time | Free angle, ±0.5° per observation |
|---|---|
| Lyncis and both Oisi moons | 97 windows |
| Add HIP 25880 2 e | One window, 17 December 1600 at 21:58:46 to 18 December at 04:17:29 |
| Add Chuntal 2 | One window, 18 December 1600 from 00:19:57 to 00:26:49 |

With the angle fixed at 0°, the first four measurements allowed 23:22:12 to 01:48:24 across midnight. The two example times tried on Chuntal 2 lay inside that range. The five-world fit below uses the [field readings](data/observations.json) without the intermediate rounding. It gave 00:23:22 with a free angle of +0.014° and 00:23:18 at 0°.

| Body | Measured solar longitude | Fitted at 0° | Signed error |
|---|---:|---:|---:|
| Lyncis 5 a | −80.100° | −79.945° | +0.155° |
| Oisi 2 a | +1.487° | +1.404° | −0.083° |
| Oisi 3 a | −153.047° | −152.949° | +0.097° |
| HIP 25880 2 e | −42.092° | −42.209° | −0.117° |
| Chuntal 2 | +126.776° | +126.778° | +0.002° |

The error is prediction minus observation, computed before rounding. Digits here support numerical comparisons. In particular, the first longitude was estimated to a tenth of a degree.

## Sensitivity checks

[recheck.py](analysis/recheck.py) reads the original pixels and repeats the fit with uniform HUD methods. This checks how a choice of measurement technique affects the result using the same evidence.

| Lyncis reading | Four HUD readings | Fitted angle | Fitted time on 18 December 1600 | RMS |
|---|---|---:|---:|---:|
| Field estimate | Frame centres | +0.005° | 00:23:25 | 0.113° |
| Field estimate | Ring centres | −0.004° | 00:23:17 | 0.106° |
| Green threshold 2 / 255 | Frame centres | +0.034° | 00:23:32 | 0.146° |
| Green threshold 2 / 255 | Ring centres | +0.025° | 00:23:24 | 0.142° |

Omitting Lyncis leaves **17** free-angle windows from the four HUD frames. Fixing the angle at 0° in advance reduces that count to one. With all five bodies and a free angle we find one window at ±0.25°, ±0.5° and ±1°, but **four** at ±2°. Uniqueness therefore depends on the observations, the assumed error budget, the orbital model and the finite calendar range.

After adding the four follow-up exposures, the eight HUD readings alone leave **one** free-angle window at ±0.5°. The HUD-only fit gives 00:23:34 with a free angle of −0.0195° and 00:23:38 at 0°. Using all seven worlds, each of the four combinations of sight and terminator reduction above gives 00:23:38 to the nearest second at fixed 0°. With the angle free the corresponding times range from 00:23:39 to 00:23:45.

A small error in the reported rotation period can also accumulate over many turns. We treat the recorded periods as fixed throughout the calculation. The results describe these exposures. Long-term drift, terrain and eclipses remain untested. We check the directions to the stars separately in [Suchi](#the-suchi-binary-test) and [Col 285 Sector XA-E c12-20](#the-circumbinary-test).

## Testing the Windows origin

We tested two dates suggested by the first five measurements. The first is the [Microsoft FILETIME origin](https://learn.microsoft.com/en-us/windows/win32/api/minwinbase/ns-minwinbase-filetime), which corresponds to −11,644,473,600 Unix seconds. The second subtracts exactly 1,209,600 seconds, or 14 days. The original fit falls 1,398 seconds after that second date. We chose the comparison before observing the two additional planets.

| Body | 1 January 1601 at 00:00 | 18 December 1600 at 00:00 | 18 December 1600 at 00:23:18 |
|---|---:|---:|---:|
| Lyncis 5 a | +31.54° | +0.12° | +0.16° |
| Oisi 2 a | +137.64° | −0.24° | −0.08° |
| Oisi 3 a | +51.33° | +0.04° | +0.10° |
| HIP 25880 2 e | +65.92° | −0.19° | −0.12° |
| Chuntal 2 | +75.01° | −5.92° | +0.00° |
| WJ-R planet 5 · first | +89.03° | −9.88° | −0.19° |
| WJ-R planet 5 · second | +89.02° | −9.89° | −0.20° |
| WJ-R planet 4 · first | −0.46° | −7.20° | −0.12° |
| WJ-R planet 4 · second | −0.38° | −7.12° | −0.04° |

Signed solar longitude errors are model minus observation, with φ fixed at 0°. Changing φ slides every error around the same circle. The best possible worst error is half the shortest arc containing all the points. With the original five worlds the lower bounds were **53.05°** for the Windows origin and **3.02°** for exactly two weeks earlier. With all nine measurements they increase to **69.05°** and **5.00°** respectively. Both exceed our ±0.5° tolerance.

These tests constrain the time used in the rotation formula. A program could read a Windows timestamp and apply an arbitrary offset before using it. The observations cannot tell us which clock Frontier reads.

## Follow-up predictions

For a fixed angle and a known rotation count, an error of `δλ` degrees in measured solar longitude translates to a timing error of `P × δλ / 360°`. Even perfect pixel measurements would leave other sources of error. The journal timestamps are given to whole seconds, and a period error `δP` can shift the fitted origin by roughly `|t − E| × |δP| / P`. Over 426 years, rounding a three-hour period to the nearest microsecond would contribute up to 0.62 seconds. This is a sensitivity estimate conditional on that rounding assumption.

| Rotation period | Time equivalent of 0.5° | Time equivalent of 0.1° |
|---|---:|---:|
| Chuntal 2 · 23 h 37 min | 118 s | 24 s |
| 14 h | 70 s | 14 s |
| 6 h | 30 s | 6 s |
| 3 h | 15 s | 3 s |

For equal angular errors and fixed φ, each world contributes in proportion to `(360° / P)²` to the curvature of the least-squares objective. Chuntal 2 accounted for 99.897% of that sum in the first fit. This is why a good fit to Chuntal alone provides little evidence for second-level accuracy.

Our next two targets were airless, low-gravity planets orbiting the same star directly. Neither carries the tidal lock flag. Their [journal scans](data/targets.json) supply the rotation periods. We kept both planets out of the fit until we had tested the following predictions.

| Planet in Lyncis Sector WJ-R b4-1 | Rotation period | Fitted clock | Midnight clock | Separation |
|---|---:|---:|---:|---:|
| 4 | 71,074.656621 s | −143.04° | −150.12° | 7.08° |
| 5 | 51,970.509553 s | +179.34° | +169.66° | 9.68° |

**These are predictions of the correction to the 1970 baseline.** The correction stays constant for a given rotation period. At exposure time, calculate the baseline solar longitude from that planet’s scan, add the appropriate correction and wrap the angle. Both start with the prime meridian along **p**. The first clock uses the original fit rounded to 00:23:18. The other starts at midnight on the same day.

## Follow-up measurements

We used the dashed ring for each [follow-up reading](data/followup.json). The first view on planet 5 points steeply down. A slight aiming error near straight down can change the compass bearing substantially. The second view caught the star closer to the horizon. Both give almost the same correction.

| Planet · shot | Latitude | Longitude | Altitude | Star azimuth | Star elevation |
|---|---:|---:|---:|---:|---:|
| 5 · first | +33.920422° | −178.634201° | 378 m | 66.78° | −71.59° |
| 5 · second | +32.104103° | −120.839104° | 2,824 m | 106.67° | −22.27° |
| 4 · first | +48.494667° | +37.552837° | 117 m | 80.33° | −25.00° |
| 4 · second | +38.117691° | −99.757301° | 375 m | 272.98° | −24.09° |

| Planet · shot | Measured solar latitude | Calculated latitude | Measured correction | Change to 00:23:18 |
|---|---:|---:|---:|---:|
| 5 · first | −25.222° | −25.137° | +179.535° | +27.94 s |
| 5 · second | −25.228° | −25.138° | +179.544° | +29.31 s |
| 4 · first | −12.448° | −12.373° | −142.916° | +24.14 s |
| 4 · second | −12.389° | −12.371° | −142.998° | +8.02 s |

For the last column multiply the wrapped difference between the observed and predicted longitudes by `P / 360°`. The two planet means are +179.5396° for planet 5 and −142.9568° for planet 4. We checked the ±0.5° bound on each individual observation. Their intersection with the first five constraints at fixed 0° reduced the allowed interval from 236 to **143 seconds**. The seven-world fit moved the reference time forward by about 20 seconds. Chuntal 2 now accounts for 19.57% of the timing weight, planet 5 for 52.39% and planet 4 for 28.01%.

For illustration, suppose each world gives an independent, unbiased solar longitude with a standard deviation of 0.1°. At fixed φ, divide that value by the square root of the sum of squared rotation rates in degrees per second. The expected standard deviation in the fitted time falls from **23.61 seconds** with five bodies to **10.45 seconds** with seven. This assumes correct rotation counts. A common bias of +0.1° would shift the result by **17.98 seconds**, calculated as `0.1° × Σ fᵢ / Σ fᵢ²`. We have no direct measurement of that bias. These examples illustrate sensitivity under different assumptions.

## The Suchi binary test

We set aside the [two Suchi observations](README.md#suchi) for an independent check. The seven-world fit fixes the clock at `E = −11,645,681,782 s` rounded to the nearest second and `φ = 0°`. Neither sighting enters the clock search, its allowed intervals or its RMS error.

The [Screenshot records](data/screenshots.json) identify the ship’s location on Suchi A 1. We read the target names from the HUD. The two locations are about 56 m apart on a sphere of radius 1,133,167.625 m. We calculated the geometry separately at each recorded time and location.

| Target | UTC | Latitude | Longitude | Altitude | Measured azimuth | Measured elevation |
|---|---:|---:|---:|---:|---:|---:|
| Suchi A | 06:16:07 | +32.425518° | +152.850174° | 252.23 m | 12.73953° | −44.13003° |
| Suchi B | 06:16:24 | +32.423576° | +152.852646° | 252.23 m | 83.70631° | −34.61002° |

The extra decimals let readers reproduce the calculation. The targeting rings sit about five and eight pixels left of the sight. Using the frame centre instead shifts the measured solar longitudes by less than 0.05° each.

### Following the two stars

In the [Suchi scans](data/suchi.json) the first parent of each star is `{"Null": 0}`, the shared barycentre. Suchi A 1 has `{"Star": 1}` as its immediate parent. We propagated the two stars separately from their scans of 30 January 2022, then computed the planet’s displacement `r` relative to A in A’s equatorial frame. Writing `A` and `B` for the stellar positions gives

```text
planet position     = A + r
planet to Suchi A   = −r
planet to Suchi B   = B − A − r
```

The second direction tests the relative positions of the two stars. Both measurements share a single planetary rotation. They give us two checks on the sky, but only one new rotation period.

### Predicting the pilot’s view

For observer latitude `b`, let `θ` be east longitude plus the meridian angle at the time of the shot. Convert both `b` and `θ` to radians. Use the planet’s equatorial axes from [the orbital calculation](#the-orbital-reference-frame). Form local east, north and up and move the observer from the planet centre to the ship. Here `v` is the appropriate planet-to-star vector above.

```text
radial = p cos(θ) + q sin(θ)
east   = −p sin(θ) + q cos(θ)
north  = n cos(b) − radial sin(b)
up     = radial cos(b) + n sin(b)
ray    = v − (R + H) up

azimuth   = atan2(ray · east, ray · north)  modulo 2π
elevation = asin((ray · up) / |ray|)
```

The predicted ranges of 5.9008 and 280.8219 light-seconds agree with the HUD labels of 5.90 and 281. We measured the angular miss as the great-circle distance between the measured and predicted directions on the sky. For their respective elevations `h₁, h₂` and azimuth difference `ΔA`, this is

```text
2 asin(sqrt(sin²((h₁ − h₂)/2) + cos(h₁) cos(h₂) sin²(ΔA/2)))
```

For the original longitude test we converted the HUD readings [back to the globe](#from-the-hud-to-the-globe) using each star’s own distance. The last column is measured minus predicted, wrapped to the shortest signed angle.

| Target | Measured latitude | Predicted latitude | Measured longitude | Predicted longitude | Longitude error |
|---|---:|---:|---:|---:|---:|
| Suchi A | +12.593° | +12.698° | −36.488° | −36.480° | −0.007° |
| Suchi B | −13.201° | −13.104° | −84.318° | −84.425° | +0.107° |

Errors use the unrounded coordinates. These checks cover direction only. We did not measure relative brightness, terrain shadows or eclipses.

For Suchi A 1, `RotationPeriod = 64883.813513 s` and `OrbitalPeriod = 64883.797169 s`. Using the latter for the surface would add `360° × (t − E) × (1/OrbitalPeriod − 1/RotationPeriod)` to its angle. At the first exposure that is +18.789°. The long baseline here runs from the rotation epoch in 1600. Orbital propagation starts at the 2022 scan.

## The circumbinary test

The [two observations on Col 285 Sector XA-E c12-20 AB 2](README.md#col285) test the same clock as Suchi. We held both parameters fixed at `1600-12-18T00:23:38Z` and `φ = 0°`. All four binary measurements are excluded from the fits and their uncertainty estimates.

### Checking the orbit with a distance

In the [three scans](data/col285.json), both stars and the planet list `{"Null": 0}` as their immediate parent. The two stars have the same orbital period of 64,004,260 seconds. The planet takes 346,455,842 seconds to go around the pair. We used the convention in EDNA’s Orrery for this wider orbit.

1. Propagate A and B in the system frame, each from its own scan.
2. Take the orbital axes of A, the first member of the pair by body ID. Keep the origin at the centre of mass. Apply the planet’s three [orbital rotations](#the-orbital-reference-frame) in these axes, then its axial tilt for the equatorial frame.
3. For planetary position `P`, the two planet-to-star vectors are `A − P` and `B − P`. Each includes the motion of the targeted star.

At the planet scan time of 06:25:44 UTC we compared `|A − P|` with the journal’s `DistanceFromArrivalLS`. A is the arrival star. Its own scan records zero distance. We divided distances in metres by 299,792,458 to obtain light-seconds.

| Source or starting axes for AB 2 | Distance to A (ls) | Difference from scan (ls) |
|---|---:|---:|
| Journal | 2,457.078704 | — |
| A’s orbital axes | 2,457.077608 | −0.001096 |
| System axes | 2,213.708395 | −243.370309 |

The control changes only the starting axes for the planet’s orbit. The distance distinguishes these two choices without using the HUD, the planet’s pole or the rotation epoch. A single distance cannot uniquely determine a three-dimensional orientation.

### Checking both directions

We used the [ship positions](data/screenshots.json) at the two exposure times, the measured target rings and the [same local projection as in Suchi](#predicting-the-pilots-view). The planet’s `RotationPeriod` is 90,829.181494 seconds and its `AxialTilt` is 0.445146 radians.

| Target | UTC | Latitude | Longitude | Altitude | Measured azimuth | Measured elevation |
|---|---|---:|---:|---:|---:|---:|
| A | 06:29:29 | −45.155346° | −113.852982° | 206.67 m | 232.83973° | −21.43731° |
| B | 06:29:49 | −45.155464° | −113.852783° | 206.67 m | 211.97432° | −23.58509° |

The predicted ranges from the ship are 2,457.0797 and 2,425.5396 light-seconds. They round to the HUD labels of 2,457 and 2,426. Converting the measured directions back to the points directly under the two stars gives the following comparison.

| Target | Measured latitude | Predicted latitude | Measured longitude | Predicted longitude | Longitude error |
|---|---:|---:|---:|---:|---:|
| A | −7.896° | −8.018° | +114.644° | +114.619° | +0.025° |
| B | −15.340° | −15.463° | +96.362° | +96.358° | +0.004° |

The measured latitudes are both about 0.12° north of the predictions. This accounts for most of the angular miss on the sky. Both targets were measured from almost the same location with the same HUD. The two small longitude residuals alone cannot establish the accuracy of the clock to a few thousandths of a degree.

## Data and verification

| File | Contents |
|---|---|
| [scans.json](data/scans.json) | Selected journal fields for nine bodies. Distances and radii in metres, periods in seconds and surface gravity in m/s². |
| [screenshots.json](data/screenshots.json) | Eighteen game captures keyed by image stem, including the earlier portrait. The five orbital frames have no surface coordinates. |
| [landmarks.json](data/landmarks.json) | Five named journal positions in the order of the targeting sequence. |
| [observations.json](data/observations.json) | Original angular estimates in degrees. The Lyncis pair describes the star’s overhead point. The other four pairs describe the local sky direction. |
| [targets.json](data/targets.json) | Two Scan excerpts used for the follow-up predictions and subsequent fit. |
| [followup.json](data/followup.json) | Four measured sky directions on planets 5 and 4 in Lyncis Sector WJ-R b4-1. The last digit of each image key is the exposure number. |
| [suchi.json](data/suchi.json) | Three Scan excerpts, the two HUD target names and the measured sky directions used to test the unchanged seven-world clock. |
| [col285.json](data/col285.json) | Three Scan excerpts, the two HUD target names and measured sky directions for the circumbinary test. |
| [SHA256SUMS](data/SHA256SUMS) | SHA-256 digests of the eighteen game captures and the E.D.N.A. diagnostic rendering. |

The journal excerpts preserve the recorded values of the listed fields. The original game images retain the capture metadata written by EDNA. The calculator requires no account, game installation, network access or catalogue download.

Run the commands in the [reproduction section](README.md#reproduce-the-calculation) from the repository root. To redraw the timing figure or check the original images, run

```sh
python3 analysis/figure.py
sha256sum -c data/SHA256SUMS
```

We tested the scripts with NumPy 2.2.4, SciPy 1.15.3 and Pillow 11.1.0. Last digits in the fits may differ slightly across numerical libraries.

### References

- Frontier Developments describes the [Scan](https://hosting.zaonce.net/community/journal/v32/Journal_Manual-v32.pdf#page=29) and [Screenshot](https://hosting.zaonce.net/community/journal/v32/Journal_Manual-v32.pdf#page=34) events in the *Player Journal* manual. The [Elite Dangerous Almanac field reference](https://github.com/Elite-Dangerous-Almanac/Almanac-Core/wiki/astro.Interface.BodyScanEvent) provides further context for the scan quantities.
- The [Elite Day/Night observation guide](https://eddaynight.de/observations/guide) documents how to use a targeted star and the cockpit scales. Its [published model](https://github.com/LouisH99/Elite-Dangerous-Day-Night-Calculator/blob/0d1317d0c6ed2395b6dcd442529a5108fb8fde72/elite_daynight_model_v16.py#L997-L1042) fits rotation parameters for individual bodies. The question here is whether the same two constants can explain several bodies. We made no head-to-head accuracy test.
- [E.D.N.A.](https://github.com/headcr4sh/edna) supplied the Orrery context. All axis definitions used in this experiment are specified above.
