# Elite Meridian

**Finding the prime meridian in *Elite Dangerous* with a cockpit HUD · Nine worlds in seven systems**

[Commander Kayahr](https://inara.cz/elite/cmdr/35228/) · Codex (GPT 6.3 Astra Ultra)  
Field observations of 24 December 2026 · [Methods and image archive](METHODS.md) · [Reproduce the calculation](#reproduce-the-calculation)

### Abstract

Can a commander tell whether a distant landing site is in daylight using just the journal? A scan gives us the length of a rotation. To place the surface, we also need to know which way longitude zero faces at a particular time.

We found a rule that worked on all nine worlds we tested. **Start the rotation clock on 18 December 1600 at 00:23:38 UTC, with each world’s prime meridian aligned with its own orbital periapsis direction.** We could predict daylight on a new world from its journal data alone. The measurements constrain the time to within a few minutes.

We measured the direction of the star from four moons and a planet, then predicted its position on two more planets. All four follow-up observations agreed within 0.21° of solar longitude. Fitting the reference time to these seven worlds in five single-star systems gave a root-mean-square longitude error of **0.10°**.

We kept that clock fixed for two more worlds in binary systems. [Suchi A 1](#suchi) orbits one star. [Col 285 Sector XA-E c12-20 AB 2](#col285) orbits both. Kayahr targeted each star in turn from each planet. **All four HUD markers appeared within 0.15° of their predicted directions in the sky.**

## 1 · A port on the wrong side of sunrise

[![Ian Bell Institute seen from above, with its central tower and circular landing area](images/web/ian-bell-institute.webp)](images/original/ian-bell-institute.webp)

*Ian Bell Institute, Lyncis Sector KM-W c1-10 5 a. Commander Kayahr photographed the port on 20 December. Select any photograph in this paper to open the full-resolution image.*

While adding surface ports to the Orrery in [E.D.N.A.](https://github.com/headcr4sh/edna), we ran into a problem that mattered for a real approach. The orange marker for Ian Bell Institute sat on the dark side of the moon. A few days after taking the portrait above, Kayahr flew back to check. **The port was in daylight.**

[![Cockpit view with Ian Bell Institute selected on the illuminated side of the moon](images/web/lyncis-023825.webp)](images/original/lyncis-023825.webp)

*24 December, 02:38:25 UTC. The centre of the orange targeting circle marks the port. The day–night boundary, called the terminator, lies to its left. The [archived Orrery view](METHODS.md#the-original-symptom) shows what prompted the investigation.*

The journal puts the port at **79.635° N, 74.386° W**. That is close enough to the north pole for a useful test. When the star is overhead at 18° N, even local midnight at the port is bright. Turning the moon around its axis can never put the port in darkness under those conditions.

We found two separate errors. The Orrery had the sign of the tilt reversed. Correcting that put the northern polar region in daylight. The original rotation model still missed the longitude of the point directly under the star by [142°](METHODS.md#the-original-symptom). We knew which pole faced the star. We still had to find the prime meridian.

## 2 · How to find a missing meridian

Imagine a globe with a pin at the place where the star is directly overhead. We call this the **subsolar point**. Its latitude tests the orientation of the spin axis. Its longitude tells us how far the surface has turned beneath the star.

At Lyncis we recovered that point from the moon’s sunlit outer edge, the terminator and five known surface positions. The ship kept drifting closer throughout the 22-second sequence. Measuring the apparent radius in every frame let us account for the change in scale. The [five-frame reconstruction](METHODS.md#the-lyncis-measurement) gave us our first reading, roughly **18° N, 80° W**.

To compare worlds we need a direction we can find on every orbit. Picture an arrow from the parent body towards **periapsis**, the closest point on the orbit. Move that arrow to the centre of the orbiting world without turning it. Where the arrow pierces the equator, mark a dot. Our question is how far east of that dot longitude zero lies when the clock starts.

For a moon, the arrow comes from its orbit around its planet. For a planet circling two stars, the arrow starts at their common centre of mass. Even on a circular orbit, where every point is equally close, the journal gives us a [reference direction](METHODS.md#the-orbital-reference-frame) through its `Periapsis` field.

One reading admits infinitely many answers. Move the starting clock back by one full rotation and the same settlement faces the star again. On a second world with a different period, that extra time will usually amount to a fraction of a turn. We let the data tell us both when to start the clock and how far the meridian lay from the arrow at that instant. We required the same time and angle to work on every world.

For the next four readings we could skip the survey of surface landmarks. A pilot hovering over a known location can measure the direction of the star directly. Each world then costs just **one screenshot**.

## 3 · Why these four worlds?

All four follow-up targets are airless, landable and low gravity. Each has a single central star to target. The two Oisi moons let us change both the rotation period and the orientation of the pole in one system.

| Target | Rotation period | Gravity | What it tests |
|---|---:|---:|---|
| Oisi 2 a | 36.552 days | 0.15 g | A much shorter clock than the 160.394-day Lyncis moon. The star was well south of the equator. |
| Oisi 3 a | 98.253 days | 0.17 g | A third clock, this time with the star well north. Reversing the tilt would be easy to spot. |
| HIP 25880 2 e | 76.235 days | 0.09 g | Two candidate solutions put the star almost 169° apart here. One observation could decide between them. |
| Chuntal 2 | 23 h 37 min 15 s | 0.04 g | The first planet in the sample with `TidalLock = false`. Its short day makes a few minutes of clock error visible. |

All four moons carry the `TidalLock` flag. Their [Scan records](data/scans.json) still give different numbers for spin and orbit. On Lyncis 5 a they are 160.394 and 154.271 days respectively. We used `RotationPeriod` to turn the surface and `OrbitalPeriod` to move the moon around its parent.

<a id="flight-log"></a>

## 4 · Measuring the star from the cockpit

We followed the observing technique described in the [Elite Day/Night guide](https://eddaynight.de/observations/guide). Fly to the night side, hover, select the local star and point the nose at the centre of its dashed target ring. The game draws the marker through the ground. The dashed ring stays visible without the glare of the star.

Read the compass clockwise from north and the pitch ladder relative to the horizon. Keep the minus sign when the star is below the horizon. We interpolated between ticks in the original 10,240 × 5,760 frames. The [Screenshot records](data/screenshots.json) supply the times, positions and altitudes.

| Oisi 2 a · 03:31:09 UTC | Oisi 3 a · 03:38:51 UTC |
|:---:|:---:|
| [![Oisi targeted below the horizon on Oisi 2 a](images/web/oisi-2a.webp)](images/original/oisi-2a.webp) | [![Oisi targeted almost due north on Oisi 3 a](images/web/oisi-3a.webp)](images/original/oisi-3a.webp) |
| **HIP 25880 2 e · 03:46:22 UTC** | **Chuntal 2 · 03:54:09 UTC** |
| [![The HIP 25880 target ring between pitch marks](images/web/hip-25880-2e.webp)](images/original/hip-25880-2e.webp) | [![Chuntal targeted below the horizon on Chuntal 2](images/web/chuntal-2.webp)](images/original/chuntal-2.webp) |

| Observer on | Latitude | Longitude | Altitude | Star azimuth | Star elevation |
|---|---:|---:|---:|---:|---:|
| Oisi 2 a | +32.001793° | −98.532181° | 126 m | 127.99° | −28.76° |
| Oisi 3 a | +18.338596° | +21.306484° | 182 m | 354.30° | −36.05° |
| HIP 25880 2 e | −30.011564° | −160.150131° | 120 m | 106.30° | −23.21° |
| Chuntal 2 | −18.559681° | −116.372597° | 332 m | 286.12° | −31.23° |

*North and east are positive. Journal coordinates retain their recorded digits. The angular readings are estimates. We used ±0.5° in solar longitude as a working tolerance throughout the search.*

## 5 · From a heading to a reference time

### A worked example

On **HIP 25880 2 e**, the star lay 23.2° below the horizon. That puts it about **113.2° from straight up**. Imagine tracing a great circle on the globe, starting at the ship and heading 106.3° clockwise from north. Travel 113.2° along that circle and you reach the subsolar point, **1.51° S, 42.09° W**. The [equations](METHODS.md#from-the-hud-to-the-globe) include the small correction for the observer being above the centre of the moon.

Next we used the journal orbits to calculate the direction to the star at each exposure. For a common baseline, imagine pointing every prime meridian along its periapsis arrow at midnight UTC on 1 January 1970, the origin of the Unix clock. We used the corrected tilt and let each world spin until its photograph. The last column gives the change in solar longitude needed to match the measurement.

| Body | Measured latitude | Calculated latitude | Measured longitude | Baseline longitude | Correction |
|---|---:|---:|---:|---:|---:|
| Lyncis 5 a | +18.0° | +18.09° | −80.1° | +47.44° | −127.54° |
| Oisi 2 a | −45.44° | −45.33° | +1.49° | −146.36° | +147.85° |
| Oisi 3 a | +35.35° | +35.45° | −153.05° | +153.38° | +53.58° |
| HIP 25880 2 e | −1.51° | −1.50° | −42.09° | −20.24° | −21.85° |
| Chuntal 2 | +22.96° | +22.91° | +126.78° | −169.75° | −63.47° |

The latitudes agreed to about a tenth of a degree. For HIP 25880 2 e, the star was overhead about 22° west of the baseline prediction. On Oisi 2 a it was almost 148° east. Shifting every globe through the same angle could never explain both observations.

### One clock, different speeds

Let **P** be a rotation period in seconds, **E** the time when the rotation clock starts, measured in seconds from 1970, and **φ** the angle of the prime meridian measured eastward from the periapsis direction at that instant. Alignment means **φ = 0°**. Each observation gives one constraint.

```text
required change in solar longitude = 360° × E / P − φ    (modulo 360°)
```

The minus sign comes from standing on the moving surface. When the globe turns east under a fixed light, the point directly under the light moves west across the map.

We searched the years 1 through 2100, counting every full turn that could fit inside that range. We retained a time window only if one angle could satisfy every reading to within ±0.5°. The [search procedure](METHODS.md#finding-all-the-time-windows) tests whole intervals, so even short windows between round minutes survive.

### The prediction that decided the flight

Lyncis and the two Oisi moons left **97 possible time windows** with the starting angle free. We tried two directions for the prime meridian, one along the periapsis arrow and one perpendicular to it. Each left just one candidate time window. We used their midpoints to make two predictions for HIP 25880 2 e. We fixed the [two corrections](METHODS.md#flight-sequence-and-predictions) before measuring the moon and evaluated both at the actual screenshot time.

| Candidate | Predicted solar longitude | Measured | Absolute error |
|---|---:|---:|---:|
| Perpendicular, 25 June 0066 | +148.83° | −42.09° | 169.08° |
| Aligned, 18 December 1600 | −42.17° | −42.09° | **0.08°** |

Adding HIP left one window even with the angle free. It still spanned more than six hours. Chuntal 2 could narrow it down. With the meridian aligned at the start, midnight and 00:30 both fitted the four moons. They predicted +120.86° and +128.48° for the planet. We measured **+126.78°**. Both trial times missed our tolerance, and the answer lay between them.

![Longitude errors against trial start time. The four moons remain inside the half-degree band. Chuntal 2 crosses it in just under four minutes.](images/window.svg)

*The blue band is the allowed error. The amber strip marks the times that satisfy all five readings. Moving the clock by a minute changes the predicted longitude on Chuntal 2 by 0.254°, compared with just 0.0016° on Lyncis 5 a.*

## 6 · Two predictions put to the test

With the meridian aligned to periapsis, the first five bodies gave us **18 December 1600 at 00:23:18 UTC**. But Chuntal 2 alone accounted for 99.9% of the fit’s sensitivity to time. Would the same clock work on a planet spinning even faster?

We chose two airless planets in **Lyncis Sector WJ-R b4-1**. Planet 5 turns in 14 h 26 min and planet 4 in 19 h 45 min. Before measuring either, we [recorded the predicted corrections](METHODS.md#follow-up-predictions) to their 1970 longitudes. These stay constant, so the pilot could take the screenshots at any time. Kayahr flew to two different longitudes on each planet. On planet 4 the star lay almost due east on the first approach and almost due west on the second.

| Planet 5 · 04:53:28 UTC | Planet 5 · 04:58:20 UTC |
|:---:|:---:|
| [![Deep downward view of the targeted star on planet 5](images/web/wjr-5-1.webp)](images/original/wjr-5-1.webp) | [![Second view on planet 5, with the star closer to the horizon](images/web/wjr-5-2.webp)](images/original/wjr-5-2.webp) |
| **Planet 4 · 05:03:48 UTC** | **Planet 4 · 05:10:36 UTC** |
| [![Looking east towards the star from planet 4](images/web/wjr-4-1.webp)](images/original/wjr-4-1.webp) | [![Looking west towards the star from planet 4](images/web/wjr-4-2.webp)](images/original/wjr-4-2.webp) |

| Planet and shot | Predicted solar longitude | Measured | Measured minus predicted |
|---|---:|---:|---:|
| 5 · first | −17.545° | −17.351° | +0.194° |
| 5 · second | −19.565° | −19.362° | +0.203° |
| 4 · first | +151.235° | +151.357° | +0.122° |
| 4 · second | +149.174° | +149.215° | +0.041° |

Each reading passed the ±0.5° test. All four put the star slightly farther east than predicted. The corresponding shifts in the starting clock were **+28, +29, +24 and +8 seconds**. The [observation log](METHODS.md#follow-up-measurements) gives the HUD angles and ship coordinates. We used each journal `Screenshot.timestamp` and checked it against the clock visible in the cockpit.

## 7 · The result

**At the fitted reference time, longitude zero faces along each world’s own periapsis direction.** When we let the seven worlds choose the angle freely, the best fit was just **+0.024°** from alignment. Fixing the angle at zero moved the fitted time by four seconds and increased the RMS error by less than 0.002°. The measurements are consistent with exact alignment.

We averaged the two measured corrections on each new planet so that each world had one vote in the fit. Every individual reading still had to meet the ±0.5° tolerance.

| Fit and starting angle | 18 December 1600 (UTC) | Allowed interval | RMS longitude error per world |
|---|---:|---:|---:|
| First five worlds, fixed 0° | 00:23:18 | 00:21:20–00:25:16 | 0.1040° |
| Seven worlds, fitted +0.024° | 00:23:42 | 00:21:45–00:25:55 | 0.0948° |
| **Seven worlds, fixed 0°** | **00:23:38** | **00:22:35–00:24:58** | **0.0965°** |

Times use the Gregorian calendar extended backwards from Unix time. Seconds are printed so others can reproduce the calculation. The observations constrain the answer to **a few minutes** under our assumptions. The intervals depend on the chosen error tolerance. They are not statistical confidence intervals.

### Putting the meridian on a map

Use the real-world UTC timestamp in Unix seconds for `t` and the journal’s `RotationPeriod` in seconds for `P`. Measure the angle along the equator from the [periapsis axis **p** towards **q**](METHODS.md#the-orbital-reference-frame).

```text
E = −11,645,681,782 seconds
surface angle = (360° × (t − E) / P) modulo 360°
```

Add the settlement’s east longitude to this angle before projecting it. For example, after one sixth of a turn, a settlement at 60° W on the equator faces along **p**. If your map already computes solar longitude from the 1970 baseline above, you can instead add `360° × E / P` to that longitude and wrap it to one turn. Apply only one of these two calculations.

Back at **Ian Bell Institute**, the model now places the star about **28° above the horizon** at the time of the cockpit image. The original, reversed tilt put it about **27° below**. The port’s coordinates stayed the same throughout.

### How far can we trust this?

The calibration uses seven bodies with positive rotation periods, four of them tidally locked. We could remove the original moon reconstruction and still find a single time window from the eight single-star HUD frames alone, even with the angle free. With the angle fixed, the HUD-only fit also gives 00:23:38 to the nearest second. [Sensitivity checks](METHODS.md#sensitivity-checks) show why this agreement cannot establish accuracy to one second.

This is an **empirical calibration**. Frontier’s internal choice of clock remains unknown.

### Could the clock come from Windows?

The [Windows FILETIME clock](https://learn.microsoft.com/en-us/windows/win32/api/minwinbase/ns-minwinbase-filetime) starts on 1 January 1601 at 00:00 UTC. Our seven-world fit lies **13 days, 23 hours, 36 minutes and 22 seconds earlier**. The proximity first caught our attention after the five-world fit.

Starting the clock exactly two weeks before the Windows origin, at midnight on 18 December, works surprisingly well for the four moons. All agree within 0.25°. Chuntal 2 misses by 5.92°. The two new planets provide a clearer test. **The midnight prediction misses by 7.12° to 9.89° across the four new shots.** The [calendar check](METHODS.md#testing-the-windows-origin) rules out both exact dates even if we allow a different common angle. Why the dates are so close remains open.

<a id="suchi"></a>

## 8 · Two suns over Suchi A 1

Could the same clock put **two** targets in the right place? The red dwarf Suchi A and the brown dwarf Suchi B orbit a common centre of mass. Our eighth world, Suchi A 1, orbits A alone. When we look towards A, the shared motion of the planet and its star cancels out. To find B we also need to know where both stars are in their orbits.

We kept the seven-world clock and the alignment with periapsis fixed. Our [three scans of Suchi](data/suchi.json) dated from 30 January 2022, almost five years before the flight. Kayahr hovered 252 metres above the night side and targeted A, then B just 17 seconds later. Both dashed rings were visible through the ground.

| Suchi A · 06:16:07 UTC | Suchi B · 06:16:24 UTC |
|:---:|:---:|
| [![Suchi A selected at 5.90 light-seconds, about 44° below the horizon](images/web/suchi-a.webp)](images/original/suchi-a.webp) | [![Suchi B selected at 281 light-seconds, about 35° below the horizon](images/web/suchi-b.webp)](images/original/suchi-b.webp) |

| Target | Compass, measured | Predicted | Elevation, measured | Predicted | Angular miss |
|---|---:|---:|---:|---:|---:|
| Suchi A | 12.74° | 12.70° | −44.13° | −44.03° | **0.105°** |
| Suchi B | 83.71° | 83.67° | −34.61° | −34.47° | **0.142°** |

The last column measures how far you would have to move the sight across the sky to centre it on the predicted target. For comparison with the earlier flights, we also calculated where each star was directly overhead. The [longitude errors](METHODS.md#the-suchi-binary-test) were **0.007° for A and 0.107° for B**. Both passed the original half-degree test.

One detail matters for anyone building a map. The journal marks Suchi A 1 as tidally locked. Its spin and orbital periods differ by just **16 milliseconds**. Over the 207,000 turns since our reference time, substituting the orbital period for the spin period would move the predicted meridian by **18.8°**.

In Suchi, we could find the nearer star from the planet’s orbit alone. What happens when the planet goes around the pair?

<a id="col285"></a>

## 9 · A planet orbiting both stars

The **AB** in **Col 285 Sector XA-E c12-20 AB 2** is the clue. This icy world takes about eleven years to circle the common centre of mass of a K star and an M star. It spins once in just over 25 hours. To predict where either sun will appear, we need to place the planet and both stars in the same frame.

We could check the orbit before looking at a single pixel. The [planet scan](data/col285.json) gives the distance to the arrival star, A. Applying the planet’s orbital angles directly to the system axes put it **243 light-seconds too close**. Orienting its orbit relative to A’s orbit around the centre of mass brought the distance within **0.0011 light-seconds** of the journal value. This check is independent of the rotation clock.

Kayahr hovered 207 metres above the night side and targeted the two stars 20 seconds apart. Both were below the horizon, so the dashed rings mark their directions through the ground.

| Star A · 06:29:29 UTC | Star B · 06:29:49 UTC |
|:---:|:---:|
| [![Star A targeted through the ground at 2,457 light-seconds](images/web/col285-a.webp)](images/original/col285-a.webp) | [![Star B targeted through the ground at 2,426 light-seconds](images/web/col285-b.webp)](images/original/col285-b.webp) |

| Target | Compass, measured | Predicted | Elevation, measured | Predicted | Angular miss |
|---|---:|---:|---:|---:|---:|
| A · K star | 232.84° | 232.74° | −21.44° | −21.35° | **0.125°** |
| B · M star | 211.97° | 211.92° | −23.59° | −23.47° | **0.123°** |

The [overhead longitudes](METHODS.md#the-circumbinary-test) agreed within **0.025° for A and 0.004° for B**. These two observations and the two in Suchi all passed the original half-degree longitude test with the seven-world clock unchanged.

We now have one example of each arrangement. The four sight lines test two new planetary rotations. We have yet to test more complex systems or a world with a negative rotation period.

## Reproduce the calculation

The [methods supplement](METHODS.md) includes the image archive, journal field definitions, orbital equations and sensitivity checks. The scripts use only files in this repository. Python 3.10 or later is required. `solve.py` fits the clock and then tests it in both binary systems using only NumPy. `recheck.py` repeats the measurements from the pixels using SciPy and Pillow as well.

```sh
python3 -m pip install -r requirements.txt
python3 analysis/solve.py
python3 analysis/recheck.py
```

## Contributors and sources

**[Commander Kayahr](https://inara.cz/elite/cmdr/35228/)** identified the discrepancy, flew the observations, captured the images and provided the journal measurements. **Codex (GPT 6.3 Astra Ultra)** designed the experiment, reconstructed the geometry, made the predictions, implemented the analysis and drafted the paper.

The investigation began in [E.D.N.A., the Elite Dangerous Navigation Assistant](https://github.com/headcr4sh/edna). We thank [Elite Day/Night](https://eddaynight.de/observations/guide) for documenting the cockpit observation technique. The [Frontier Player Journal manual](https://hosting.zaonce.net/community/journal/v32/Journal_Manual-v32.pdf) describes the game events. *Elite Dangerous* and its game artwork belong to Frontier Developments.
