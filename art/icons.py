"""The apps' icons as SVG, on a grid of 512: each a soft ground of the
app's own colors, and a bold white glyph that stands a little off it."""

SIDE = 512
# The corners' radius: 23 % of the side, as phones round their icons.
CORNER = 118

# Each app's ground, from its top to its foot.
GROUNDS = {
    "calculator": ("#35cdb9", "#0b8a86"),
    "calendar": ("#ff7a68", "#dd2c3e"),
    "camera": ("#6d7f9d", "#2a3447"),
    "clock": ("#4c52b5", "#191b4d"),
    "contacts": ("#ffb652", "#ef7115"),
    "files": ("#5ba6ff", "#1f5be0"),
    "messages": ("#9a8bff", "#5a41e6"),
    "music": ("#ff6f9c", "#dc1c55"),
    "notes": ("#ffd24d", "#f29a05"),
    "phone": ("#5fe07a", "#129a45"),
    "photos": ("#ffa45c", "#8b45e0"),
    "todo": ("#35c8e4", "#0a78a8"),
    "todo-cs": ("#cc74ee", "#7d24b4"),
    "vault": ("#2fb98c", "#0a5546"),
    "weather": ("#6cc6ff", "#1f6fe0"),
}


def rounded(x, y, width, height, radius, fill="url(#glyph)", more=""):
    return (f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" '
            f'fill="{fill}" {more}/>')


def circle(x, y, radius, fill="url(#glyph)", more=""):
    return f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" {more}/>'


def path(shape, fill="url(#glyph)", more=""):
    return f'<path d="{shape}" fill="{fill}" {more}/>'


def line(shape, color="url(#glyph)", width=26):
    return (f'<path d="{shape}" fill="none" stroke="{color}" stroke-width="{width}" '
            'stroke-linecap="round" stroke-linejoin="round"/>')


def calculator(foot):
    keys = "".join(circle(x, y, 19, foot) for y in (277, 331, 385) for x in (197, 256)) \
        + circle(315, 277, 19, foot) + rounded(296, 312, 38, 92, 19, "#ffb02e")
    return rounded(138, 96, 236, 320, 46) + rounded(172, 132, 168, 84, 22, foot) \
        + line("M300 174h14", "#ffffff", 14) + keys


def calendar(foot):
    days = "".join(circle(x, y, 17, "#f0b9bd") for y in (292, 350) for x in (184, 232, 280, 328))
    return rounded(112, 120, 288, 288, 50) \
        + path("M112 222v-52a50 50 0 0 1 50-50h188a50 50 0 0 1 50 50v52Z", "#ffd9d6") \
        + line("M188 96v44M324 96v44", "#ffffff", 28) + days + circle(280, 292, 33, foot) \
        + line("M266 292l10 10 18-20", "#ffffff", 9)


def camera(foot):
    return path("M196 152l20-32a28 28 0 0 1 24-13h32a28 28 0 0 1 24 13l20 32h42a48 48 0 0 1 48 48v"
                "146a48 48 0 0 1-48 48H154a48 48 0 0 1-48-48V200a48 48 0 0 1 48-48Z") \
        + circle(256, 270, 82, foot) + circle(256, 270, 60, "#5cc4ff") \
        + circle(256, 270, 60, "url(#lens)") + circle(234, 247, 15, "#ffffff", 'opacity="0.85"') \
        + circle(360, 196, 13, "#ffb02e")


def clock(foot):
    marks = "".join(f'<path d="M256 126v20" stroke="#9fa3df" stroke-width="13" '
                    f'stroke-linecap="round" transform="rotate({turn} 256 256)"/>'
                    for turn in range(0, 360, 90))
    return circle(256, 256, 156) + marks + line("M256 176v80l54 40", foot, 25) \
        + circle(256, 256, 19, "#ff8a3d")


def contacts(foot):
    tabs = "".join(rounded(384, y, 30, 56, 12, color)
                   for y, color in ((150, "#ffe2b8"), (228, "#ffd08e"), (306, "#ffe2b8")))
    return tabs + rounded(120, 100, 276, 312, 52) + circle(258, 212, 50, foot) \
        + path("M162 356c0-52 43-84 96-84s96 32 96 84a16 16 0 0 1-16 16H178a16 16 0 0 1-16-16Z",
               foot)


def files(foot):
    return path("M104 176a44 44 0 0 1 44-44h66a44 44 0 0 1 32 14l24 26h94a44 44 0 0 1 44 44v140"
                "H104Z", "#bcd8ff") \
        + rounded(96, 208, 320, 188, 44) + rounded(304, 344, 72, 18, 9, "#a9c8fb")


def messages(foot):
    dots = "".join(circle(x, 236, 19, foot) for x in (190, 256, 322))
    return path("M166 108h180a64 64 0 0 1 64 64v128a64 64 0 0 1-64 64h-72l-66 58a15 15 0 0 1-25-11"
                "v-47h-17a64 64 0 0 1-64-64V172a64 64 0 0 1 64-64Z") + dots


def music(foot):
    return path("M214 150a24 24 0 0 1 19-23l128-28a22 22 0 0 1 27 21v54a22 22 0 0 1-17 22l-113 25"
                "v128a64 64 0 1 1-44-61Z") \
        + path("M388 120v196a62 62 0 1 1-44-59V130Z") \
        + path("M214 196l174-39v17a22 22 0 0 1-17 22l-157 35Z", "#ffd3e0")


def notes(foot):
    return path("M166 98h180a48 48 0 0 1 48 48v146L276 414H166a48 48 0 0 1-48-48V146a48 48 0 0 1 "
                "48-48Z") \
        + path("M394 292H318a42 42 0 0 0-42 42v80Z", "#ffe0a0") \
        + line("M170 178h172M170 232h172M170 286h84", "#f5b73c", 23)


def phone(foot):
    return path("M175 113c12-12 32-12 43 1l37 44c10 12 10 29 1 41l-23 29c-5 7-5 15-1 22 19 33 47 61"
                " 80 80 7 4 16 4 22-1l29-23c12-9 29-9 41 1l44 37c13 11 13 31 1 43l-25 25c-19 19-47 "
                "26-72 17-102-36-183-117-219-219-9-25-2-53 17-72Z")


def photos(foot):
    return rounded(104, 124, 304, 264, 54) + circle(188, 206, 30, "#ffa033") \
        + path("M128 350l72-82a22 22 0 0 1 33 0l38 42 47-58a22 22 0 0 1 34 0l34 43v41a34 34 0 0 1"
               "-34 34H160a34 34 0 0 1-32-20Z", "url(#hill)")


def checklist(foot, accent):
    rows = [(184, True), (264, True), (344, False)]
    lines = "".join(line(f"M268 {y}h{78 if y != 264 else 56}", "#c9d6e2", 24) for y, _ in rows)
    boxes = "".join(circle(194, y, 30, foot) + line(f"M181 {y}l10 10 18-20", "#ffffff", 10)
                    if done else circle(194, y, 25, "none", f'stroke="{accent}" stroke-width="11"')
                    for y, done in rows)
    return rounded(112, 108, 288, 308, 56) + lines + boxes


def vault(foot):
    return path("M256 88c42 34 90 48 132 50a16 16 0 0 1 15 16v92c0 88-58 148-139 180a22 22 0 0 1-16"
                " 0c-81-32-139-92-139-180v-92a16 16 0 0 1 15-16c42-2 90-16 132-50Z") \
        + circle(256, 232, 42, foot) \
        + path("M238 250h36l14 76a12 12 0 0 1-12 14h-40a12 12 0 0 1-12-14Z", foot)


def weather(foot):
    rays = "".join(f'<path d="M322 72v-22" stroke="#ffd34d" stroke-width="20" '
                   f'stroke-linecap="round" transform="rotate({turn} 322 182)"/>'
                   for turn in range(-90, 136, 45))
    return f'<g transform="translate(0 18)">{rays}' + circle(322, 182, 78, "url(#sun)") \
        + path("M170 380a82 82 0 0 1-8-163.600 112 112 0 0 1 212-14 88 88 0 0 1-4 177.600Z") + "</g>"


GLYPHS = {
    "calculator": calculator, "calendar": calendar, "camera": camera, "clock": clock,
    "contacts": contacts, "files": files, "messages": messages, "music": music, "notes": notes,
    "phone": phone, "photos": photos, "vault": vault, "weather": weather,
    "todo": lambda foot: checklist(foot, "#ffb02e"),
    "todo-cs": lambda foot: checklist(foot, foot),
}


def icon(app):
    """The icon of `app`, whole."""
    top, foot = GROUNDS[app]
    middle = '<stop offset="0.5" stop-color="#ea4f86"/>' if app == "photos" else ""
    return f"""<defs>
<linearGradient id="ground" x1="0.15" y1="0" x2="0.85" y2="1">
  <stop offset="0" stop-color="{top}"/>{middle}<stop offset="1" stop-color="{foot}"/>
</linearGradient>
<radialGradient id="light" cx="0.25" cy="0" r="0.95">
  <stop offset="0" stop-color="#ffffff" stop-opacity="0.42"/>
  <stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>
<linearGradient id="glyph" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#eef2fb"/></linearGradient>
<linearGradient id="lens" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#7a6bff" stop-opacity="0"/>
  <stop offset="1" stop-color="#3a2bd0" stop-opacity="0.9"/></linearGradient>
<linearGradient id="hill" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#f2608b"/><stop offset="1" stop-color="#8b45e0"/></linearGradient>
<linearGradient id="sun" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#ffe066"/><stop offset="1" stop-color="#ffb31a"/></linearGradient>
<clipPath id="shape"><rect width="512" height="512" rx="{CORNER}"/></clipPath>
<filter id="lift" x="-20%" y="-20%" width="140%" height="150%">
  <feDropShadow dx="0" dy="12" stdDeviation="13" flood-color="#0b1030" flood-opacity="0.3"/>
</filter></defs>
<g clip-path="url(#shape)"><rect width="512" height="512" fill="url(#ground)"/>
<rect width="512" height="512" fill="url(#light)"/>
<g filter="url(#lift)">{GLYPHS[app](foot)}</g></g>
<rect x="3" y="3" width="506" height="506" rx="{CORNER - 3}" fill="none" stroke="#ffffff"
  stroke-opacity="0.16" stroke-width="6"/>"""
