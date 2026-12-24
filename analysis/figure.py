"""Generate the time sensitivity plot from the measured longitudes."""

from pathlib import Path

from solve import intervals, read, reduce_observations, seconds, wrap

ROOT = Path(__file__).resolve().parents[1]
rate, _, delta = reduce_observations(read("observations"))
zero = seconds("1600-12-18T00:00:00Z")
[(lo, hi)] = intervals(rate, delta, 0)
colours = ["#6ad9ff", "#cfadff", "#93edbc", "#fff3c9", "#ff9148"]
names = ["Lyncis 5 a", "Oisi 2 a", "Oisi 3 a", "HIP 25880 2 e", "Chuntal 2"]
svg = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="492" viewBox="0 0 1040 492">
<title>Why a fast planet narrows the time window</title>
<desc>With the prime meridian aligned with periapsis at the trial epoch, the four moons stay within half a degree for the whole half-hour. Chuntal crosses the same band in under four minutes.</desc>
<rect width="1040" height="492" rx="14" fill="#091622"/>
<defs><clipPath id="plot"><rect x="88" y="106" width="900" height="280"/></clipPath></defs>
<g fill="#eaf3fa" font-family="DejaVu Sans, sans-serif" font-size="16">''']
add = svg.append


def label(x, y, text, anchor="start", size=16, colour="#dfeaf1", weight="normal"):
    add(f'<text x="{x:.2f}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
        f'font-weight="{weight}" fill="{colour}">{text}</text>')


def x(t):
    return 88 + (t-zero)/2


def y(degrees):
    return 246 - degrees*140


label(34, 39, "How much does a minute matter?", size=25, weight="bold")
label(34, 71, "Solar longitude error in degrees   /   initial alignment with periapsis", colour="#a7bac9")
label(988, 70, "00:21:20 – 00:25:16", "end", 18, "#ffb274", "bold")
add('<rect x="88" y="176" width="900" height="140" fill="#19404a"/>')
add(f'<rect x="{x(lo):.2f}" y="106" width="{x(hi)-x(lo):.2f}" height="280" fill="#ffae62" opacity=".18"/>')
for v in (-1, -0.5, 0, 0.5, 1):
    label(72, y(v)+6, f"{v:+.1f}°" if v else "0°", "end")
    add(f'<path d="M88 {y(v)}h900" stroke="#7993a1" opacity=".72"/>')
for m in range(0, 31, 5):
    u = x(zero + m*60)
    add(f'<path d="M{u} 106v280" stroke="#7993a1" opacity=".35"/>')
    label(u, 411, f"00:{m:02}", "middle")
label(538, 440, "Candidate reference time on 18 December 1600", "middle", 16, "#bdcfda")
for j, (r, d, colour, name, left) in enumerate(zip(rate, delta, colours, names, [66, 240, 392, 552, 796])):
    v = wrap(r*zero - d)
    dash = ' stroke-dasharray="7 4"' if j in (1, 2) else ""
    add(f'<path d="M88 {y(v):.3f} L988 {y(v+r*1800):.3f}" clip-path="url(#plot)" '
        f'stroke="{colour}" stroke-width="{4 if j==4 else 2.5}"{dash}/>')
    add(f'<path d="M{left} 468h34" stroke="{colour}" stroke-width="3"{dash}/>')
    label(left+44, 474, name, colour=colour)
add('</g></svg>')
(ROOT / "images/window.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")
