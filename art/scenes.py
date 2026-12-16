"""Pictures for the demo data: photos as a phone's gallery has them
(landscapes, a city at night, tiles, tulips) and covers for its songs. All
drawn here; nothing is anybody's."""
import math
import random


def fade(name, colors, flat=False):
    """A gradient from the top to the foot, or from the left."""
    last = len(colors) - 1
    stops = "".join(f'<stop offset="{at / last:.3f}" stop-color="{color}"/>'
                    for at, color in enumerate(colors))
    end = 'x2="1" y2="0"' if flat else 'x2="0" y2="1"'
    return f'<linearGradient id="{name}" x1="0" y1="0" {end}>{stops}</linearGradient>'


def ground(width, height, colors):
    return fade("sky", colors) + f'<rect width="{width}" height="{height}" fill="url(#sky)"/>'


def glow(x, y, radius, color, strength=0.8):
    return (f'<radialGradient id="glow{x:.0f}"><stop offset="0" stop-color="{color}" '
            f'stop-opacity="{strength}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/>'
            f'</radialGradient><circle cx="{x}" cy="{y}" r="{radius}" fill="url(#glow{x:.0f})"/>')


def ridge(width, height, level, rough, seed, fill, steps=90):
    """A line of hills or peaks across the picture, filled down to its foot."""
    waves = random.Random(seed)
    parts = [(waves.uniform(0.6, 7) * n, waves.uniform(0, 6.3), rough / (n ** 0.85 + 0.4))
             for n in range(1, 7)]
    points = []
    for step in range(steps + 1):
        at = step / steps
        lift = sum(math.sin(at * rate + phase) * size for rate, phase, size in parts)
        points.append(f"{at * width:.0f},{level - lift:.0f}")
    return f'<polygon points="0,{height} {" ".join(points)} {width},{height}" fill="{fill}"/>'


def peaks(width, height, level, rise, seed, fill, snow=None):
    """Sharp mountains, snow on their tops."""
    places, x, shapes = random.Random(seed), -width * 0.1, ""
    while x < width * 1.05:
        wide, high = places.uniform(0.28, 0.5) * width, places.uniform(0.6, 1) * rise
        top = (x + wide * places.uniform(0.42, 0.58), level - high)
        shapes += (f'<polygon points="{x:.0f},{height} {x:.0f},{level:.0f} {top[0]:.0f},{top[1]:.0f}'
                   f' {x + wide:.0f},{level:.0f} {x + wide:.0f},{height}" fill="{fill}"/>')
        if snow:
            part = 0.32
            left = top[0] - (top[0] - x) * part, top[1] + high * part
            right = top[0] + (x + wide - top[0]) * part, top[1] + high * part
            notch = top[0], top[1] + high * part * 0.72
            shapes += (f'<polygon points="{top[0]:.0f},{top[1]:.0f} {right[0]:.0f},{right[1]:.0f} '
                       f'{notch[0] + 14:.0f},{notch[1]:.0f} {notch[0] - 10:.0f},{right[1]:.0f} '
                       f'{notch[0] - 34:.0f},{notch[1]:.0f} {left[0]:.0f},{left[1]:.0f}" '
                       f'fill="{snow}"/>')
        x += wide * places.uniform(0.5, 0.72)
    return shapes


def trees(width, level, count, seed, fill, tall=90):
    places = random.Random(seed)
    shapes = ""
    for _ in range(count):
        x, high = places.uniform(0, width), places.uniform(0.6, 1.2) * tall
        base = level + places.uniform(-6, 30)
        for part in (1.0, 0.76, 0.5):
            wide = high * 0.36 * part
            top = base - high * (1.3 - part)
            shapes += (f'<polygon points="{x:.0f},{top - high * 0.36:.0f} {x + wide:.0f},{top:.0f} '
                       f'{x - wide:.0f},{top:.0f}" fill="{fill}"/>')
        shapes += f'<rect x="{x - 3:.0f}" y="{base - high * 0.3:.0f}" width="6" height="{high * 0.4:.0f}" fill="{fill}"/>'
    return shapes


def clouds(width, level, count, seed, color="#ffffff", strength=0.75):
    places, shapes = random.Random(seed), ""
    for _ in range(count):
        x, y = places.uniform(0, width), level + places.uniform(-70, 70)
        size = places.uniform(60, 130)
        for dx, dy, part in ((-0.9, 0.16, 0.55), (0, 0, 0.8), (0.9, 0.14, 0.6), (0.3, 0.2, 0.8)):
            shapes += (f'<ellipse cx="{x + dx * size:.0f}" cy="{y + dy * size:.0f}" '
                       f'rx="{size * part:.0f}" ry="{size * part * 0.5:.0f}"/>')
    return (f'<filter id="soft"><feGaussianBlur stdDeviation="11"/></filter><g fill="{color}" '
            f'opacity="{strength}" filter="url(#soft)">{shapes}</g>')


def stars(width, height, count, seed):
    places = random.Random(seed)
    return "".join(f'<circle cx="{places.uniform(0, width):.0f}" cy="{places.uniform(0, height):.0f}"'
                   f' r="{places.uniform(0.8, 2.8):.1f}" fill="#fff" '
                   f'opacity="{places.uniform(0.35, 1):.2f}"/>' for _ in range(count))


def mountain_lake(w, h):
    sky = ground(w, h, ["#2f7fd6", "#8cc4f2", "#e9f3fb"]) + clouds(w, h * 0.16, 5, 4)
    far = peaks(w, h, h * 0.56, h * 0.36, 5, "#6f8fb5", "#f6fafe")
    near = ridge(w, h, h * 0.55, 34, 9, "#3f6b4f") + trees(w, h * 0.58, 60, 3, "#234b38")
    lake = (fade("lake", ["#6fb0d8", "#2c6f9e", "#174a70"])
            + f'<rect y="{h * 0.62}" width="{w}" height="{h * 0.38}" fill="url(#lake)"/>')
    shine = "".join(f'<rect x="{x}" y="{h * y:.0f}" width="{wide}" height="4" rx="2" fill="#fff" '
                    f'opacity="0.28"/>' for x, y, wide in
                    ((w * 0.2, 0.69, 210), (w * 0.5, 0.74, 320), (w * 0.12, 0.81, 260),
                     (w * 0.56, 0.87, 240)))
    return sky + far + near + lake + shine


def sunset_sea(w, h):
    sun = glow(w * 0.5, h * 0.52, h * 0.42, "#fff0b0", 0.9) \
        + f'<circle cx="{w * 0.5}" cy="{h * 0.5}" r="{w * 0.09}" fill="#fff3c9"/>'
    sea = (fade("sea", ["#f08a4b", "#a6476b", "#2b1f4e"])
           + f'<rect y="{h * 0.56}" width="{w}" height="{h * 0.44}" fill="url(#sea)"/>')
    path = "".join(f'<rect x="{w * 0.5 - wide / 2:.0f}" y="{h * (0.575 + n * 0.036):.0f}" '
                   f'width="{wide}" height="9" rx="4" fill="#ffe9ad" opacity="{0.9 - n * 0.08:.2f}"/>'
                   for n, wide in enumerate((150, 240, 170, 300, 210, 330, 200, 280, 160, 220)))
    boat = (f'<g transform="translate({w * 0.72} {h * 0.57}) scale(1.5)" fill="#23173d">'
            '<path d="M-46 0h92l-16 20h-60Z"/><path d="M-4-6v-86l48 82ZM-10-8v-62l-30 60Z"/></g>')
    return ground(w, h, ["#3b2a6b", "#b04a78", "#f7894a", "#ffd07a", "#ffd07a"]) + sun \
        + clouds(w, h * 0.24, 4, 12, "#ffb08a", 0.5) + sea + path + boat


def dunes(w, h):
    return ground(w, h, ["#4aa3e0", "#b7dcf0", "#fbe9c8"]) \
        + glow(w * 0.78, h * 0.16, h * 0.2, "#fffbe0", 0.95) \
        + ridge(w, h, h * 0.52, 60, 21, "#e9b872") + ridge(w, h, h * 0.63, 80, 24, "#d99a52") \
        + ridge(w, h, h * 0.78, 70, 28, "#c27f3c") + ridge(w, h, h * 0.93, 50, 33, "#9d5f2c") \
        + "".join(f'<g transform="translate({w * x:.0f} {h * 0.585:.0f}) scale(1.35)" '
                  'fill="#5c3517"><path d="M-30 0l4-34q2-12 14-12 6-16 14 0 6-14 14 0 14 2 14 14l3 '
                  '32h-6l-5-22H2l-6 22h-6l2-24h-8l-5 24Z"/><path d="M-26-34q-18-6-18-26l-12 2 2-8 '
                  '18-2q6 18 16 20Z"/></g>' for x in (0.26, 0.38, 0.5))


def night_city(w, h):
    places, blocks = random.Random(8), ""
    for depth, (color, level) in enumerate((("#2b2f63", 0.46), ("#1c1f48", 0.56), ("#0f1130", 0.68))):
        x = -20
        while x < w:
            wide, high = places.uniform(70, 150), places.uniform(0.1, 0.3) * h
            top = h * level - high
            blocks += (f'<rect x="{x:.0f}" y="{top:.0f}" width="{wide:.0f}" height="{h - top:.0f}" '
                       f'fill="{color}"/>')
            for row in range(int((h * 0.9 - top) // 34)):
                for column in range(int(wide // 26)):
                    if places.random() < 0.34 + depth * 0.08:
                        blocks += (f'<rect x="{x + 9 + column * 26:.0f}" y="{top + 14 + row * 34:.0f}"'
                                   f' width="12" height="17" rx="2" fill="'
                                   f'{places.choice(("#ffd98a", "#ffe9b8", "#ffb95e"))}" '
                                   f'opacity="{0.35 + depth * 0.28:.2f}"/>')
            x += wide + places.uniform(4, 22)
    moon = glow(w * 0.76, h * 0.14, w * 0.26, "#c9d4ff", 0.6) \
        + f'<circle cx="{w * 0.76}" cy="{h * 0.14}" r="{w * 0.06}" fill="#f3f5ff"/>'
    return ground(w, h, ["#070a24", "#232a66", "#6a4a8c"]) + stars(w, h * 0.4, 130, 2) + moon + blocks


def tulips(w, h):
    places, flowers = random.Random(6), ""
    for row in range(11):
        size = 0.4 + row * 0.2
        y = h * (0.5 + row ** 1.45 * 0.0168)
        for _ in range(int(30 - row * 1.6)):
            x = places.uniform(-20, w + 20)
            color = places.choice(("#e8304a", "#f0506a", "#ff8a3c", "#ffd23f", "#e8304a", "#d81f60"))
            flowers += (f'<g transform="translate({x:.0f} {y + places.uniform(-12, 12):.0f}) '
                        f'scale({size:.2f})"><path d="M0 0v70" stroke="#2f7a3a" stroke-width="7"/>'
                        f'<path d="M2 62q24-12 30-44-26 4-30 36Z" fill="#3d9448"/>'
                        f'<path d="M-22-30q6 12 10 2 6-18 12-18t12 18q4 10 10-2 8 40-22 42-30-2-22-42Z"'
                        f' fill="{color}"/></g>')
    return ground(w, h, ["#3f97e6", "#bfe0f7", "#d9efd0"]) + clouds(w, h * 0.18, 5, 3) \
        + peaks(w, h, h * 0.5, h * 0.22, 14, "#8fa9c8", "#ffffff") \
        + ridge(w, h, h * 0.5, 22, 4, "#5aa35a") \
        + f'<rect y="{h * 0.52}" width="{w}" height="{h}" fill="#3a8744"/>' + flowers


def tiles(w, h):
    """Blue tiles, as the old cities' walls have them."""
    side, shapes = w / 4, ""
    for row in range(int(h / side) + 1):
        for column in range(4):
            x, y = column * side + side / 2, row * side + side / 2
            petals = "".join(f'<ellipse rx="{side * 0.11:.0f}" ry="{side * 0.27:.0f}" '
                             f'cy="{-side * 0.21:.0f}" fill="{color}" transform="rotate({turn})"/>'
                             for turn, color in [(t, "#f4f7fb") for t in range(0, 360, 90)]
                             + [(t, "#35c0d8") for t in range(45, 360, 90)])
            shapes += (f'<g transform="translate({x:.0f} {y:.0f})"><rect x="{-side / 2:.0f}" '
                       f'y="{-side / 2:.0f}" width="{side:.0f}" height="{side:.0f}" fill="'
                       f'{"#1746a2" if (row + column) % 2 else "#0f3685"}"/>'
                       f'<rect x="{-side * 0.36:.0f}" y="{-side * 0.36:.0f}" width="{side * 0.72:.0f}" '
                       f'height="{side * 0.72:.0f}" fill="#1f6fc4" transform="rotate(45)"/>{petals}'
                       f'<circle r="{side * 0.1:.0f}" fill="#f3b93f"/>'
                       f'<rect x="{-side / 2:.0f}" y="{-side / 2:.0f}" width="{side:.0f}" '
                       f'height="{side:.0f}" fill="none" stroke="#e7c677" stroke-width="5"/></g>')
    shade = ('<linearGradient id="shade" x1="0" y1="0" x2="1" y2="1"><stop offset="0" '
             'stop-color="#fff" stop-opacity="0.22"/><stop offset="1" stop-color="#001" '
             'stop-opacity="0.4"/></linearGradient>')
    return shapes + shade + f'<rect width="{w}" height="{h}" fill="url(#shade)"/>'


def snow_forest(w, h):
    return ground(w, h, ["#7fa8d8", "#d6e5f5", "#f8fafd"]) \
        + peaks(w, h, h * 0.5, h * 0.3, 31, "#a9bfda", "#ffffff") \
        + trees(w, h * 0.56, 70, 5, "#5b7f93", h * 0.09) \
        + ridge(w, h, h * 0.6, 18, 7, "#eef4fb") + trees(w, h * 0.72, 26, 9, "#2f5566", h * 0.17) \
        + ridge(w, h, h * 0.8, 26, 11, "#ffffff") + stars(w, h, 170, 4)


def balloons(w, h):
    def balloon(x, y, size, colors):
        stripes = "".join(f'<path d="M0-100C{-dx} -96 {-dx} 40 0 78C{dx} 40 {dx} -96 0 -100Z" '
                          f'fill="{color}"/>' for dx, color in zip((104, 66, 26), colors))
        return (f'<g transform="translate({w * x:.0f} {h * y:.0f}) scale({size})">{stripes}'
                '<path d="M-18 74l6 34M18 74l-6 34" stroke="#5b3a22" stroke-width="3"/>'
                '<rect x="-14" y="106" width="28" height="22" rx="5" fill="#7a4a26"/></g>')
    return ground(w, h, ["#4a7fd0", "#f3b7a0", "#ffe0b0"]) + clouds(w, h * 0.5, 6, 8, "#fff", 0.6) \
        + ridge(w, h, h * 0.8, 46, 17, "#b5776a") + ridge(w, h, h * 0.9, 40, 18, "#7d4b50") \
        + balloon(0.36, 0.34, 2.3, ("#e8404f", "#ffd23f", "#f5f0e6")) \
        + balloon(0.76, 0.2, 1.1, ("#2b8fd0", "#ffffff", "#2b8fd0")) \
        + balloon(0.78, 0.56, 0.8, ("#f08a24", "#ffe08a", "#d9432f"))


def tea(w, h):
    """A bowl of green tea on a blue cloth."""
    cotton = "".join(f'<path d="M0-{w * 0.3:.0f}q26 34 0 66q-26-32 0-66Z" fill="#f5f8fc" '
                     f'transform="translate({w * 0.5} {h * 0.5}) rotate({turn})"/>'
                     for turn in range(0, 360, 30))
    cloth = "".join(f'<rect x="{n * 74}" width="26" height="{h}" fill="#ffffff" opacity="0.09"/>'
                    f'<rect y="{n * 74}" width="{w}" height="26" fill="#ffffff" opacity="0.09"/>'
                    for n in range(24))
    x, y = w * 0.5, h * 0.5
    return ground(w, h, ["#3a6f9f", "#274f78"]) + cloth \
        + f'<ellipse cx="{x + 26}" cy="{y + 40}" rx="{w * 0.37}" ry="{w * 0.37}" opacity="0.3"/>' \
        + f'<circle cx="{x}" cy="{y}" r="{w * 0.36}" fill="#ffffff"/>' \
        + f'<circle cx="{x}" cy="{y}" r="{w * 0.335}" fill="#1c4fa0"/>' + cotton \
        + f'<circle cx="{x}" cy="{y}" r="{w * 0.215}" fill="#e9eef4"/>' \
        + f'<circle cx="{x}" cy="{y}" r="{w * 0.195}" fill="#c9b458"/>' \
        + f'<ellipse cx="{x - 46}" cy="{y - 52}" rx="62" ry="30" fill="#fff" opacity="0.4" ' \
        f'transform="rotate(-38 {x - 46} {y - 52})"/>'


def autumn_road(w, h):
    places, leaves = random.Random(13), ""
    for side in (-1, 1):
        for n in range(9, 0, -1):
            size = 1.9 / n ** 0.75
            x, y = w * 0.5 + side * (w * 0.62 / n ** 0.72 + 8), h * (0.5 + 0.34 / n)
            leaves += (f'<rect x="{x - 15 * size:.0f}" y="{y - 260 * size:.0f}" '
                       f'width="{30 * size:.0f}" height="{270 * size:.0f}" fill="#5b3a26"/>')
            for _ in range(15):
                color = places.choice(("#e8862a", "#f2a93b", "#d35b26", "#f6c657", "#c9471f"))
                leaves += (f'<circle cx="{x + places.gauss(0, 88) * size:.0f}" '
                           f'cy="{y + (-330 + places.gauss(0, 74)) * size:.0f}" '
                           f'r="{places.uniform(46, 82) * size:.0f}" fill="{color}" opacity="0.93"/>')
    road = (fade("road", ["#b9a08a", "#6c5a55"])
            + f'<polygon points="{w * 0.485},{h * 0.52} {w * 0.515},{h * 0.52} {w * 0.95},{h} '
            f'{w * 0.05},{h}" fill="url(#road)"/>')
    return ground(w, h, ["#8fc3ea", "#fbe3b4", "#fbe3b4"]) \
        + glow(w * 0.5, h * 0.46, h * 0.3, "#fff6d6", 0.9) \
        + f'<rect y="{h * 0.52}" width="{w}" height="{h}" fill="#a8742f"/>' + road + leaves


PHOTOS = [mountain_lake, sunset_sea, tiles, balloons, night_city, tulips, autumn_road, dunes, tea,
          snow_forest]


def cover(number):
    """A song's cover, 600 by 600: a few bold shapes."""
    rings = "".join(f'<circle cx="300" cy="300" r="{r}" fill="none" stroke="#fff" stroke-width="10" '
                    f'opacity="{1 - r / 330:.2f}"/>' for r in range(40, 300, 42))
    bars = "".join(f'<rect x="{78 + n * 40}" y="{300 - high / 2}" width="22" height="{high}" rx="11" '
                   'fill="#fff" opacity="0.92"/>' for n, high in
                   enumerate((90, 180, 130, 280, 210, 340, 190, 260, 120, 200, 80, 120)))
    return [
        ground(600, 600, ["#2a1a5e", "#e0457b", "#ffb35c"])
        + '<circle cx="300" cy="330" r="130" fill="#ffe9a8"/>' + ridge(600, 600, 420, 40, 3, "#3a1c52")
        + ridge(600, 600, 500, 36, 8, "#1d0f33"),
        ground(600, 600, ["#0d1b4c", "#24408f"]) + stars(600, 600, 110, 5) + rings,
        ground(600, 600, ["#0fb6a8", "#0a5b78"]) + bars,
        tiles(600, 600),
        ground(600, 600, ["#ff9d4d", "#e63f5c"])
        + '<path d="M0 420Q150 300 300 420T600 420V600H0Z" fill="#fff" opacity="0.35"/>'
        '<path d="M0 480Q150 360 300 480T600 480V600H0Z" fill="#fff" opacity="0.5"/>'
        '<circle cx="410" cy="190" r="76" fill="#fff3d0"/>',
        night_city(600, 600),
        ground(600, 600, ["#d7f0c2", "#5fb36a"])
        + "".join(f'<ellipse cx="300" cy="190" rx="52" ry="120" fill="#fff" opacity="0.85" '
                  f'transform="rotate({turn} 300 300)"/>' for turn in range(0, 360, 60))
        + '<circle cx="300" cy="300" r="56" fill="#ffc23c"/>',
    ][number]


COVERS = 7
