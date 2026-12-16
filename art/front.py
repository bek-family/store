"""The front's banners, drawn: each a ground 1600 by 640, dark enough at
its left for white words, and what stands at its end, 720 by 640 — two of
the app's screens, leaning, or its motif."""
import base64
import io

from PIL import Image

from chrome import page_drawn
from icons import icon

GROUND, ART = (1600, 640), (720, 640)

# Each banner's ground: its colors from the left to the right, and the soft
# lights on it.
GROUNDS = {
    "weather": (["#0f3474", "#15458e", "#4d9bee"], ["#ffd36b", "#8fd0ff"]),
    "vault": (["#05332a", "#0a5546", "#1d8f6e"], ["#5ff0c0", "#0f7f8f"]),
    "notes": (["#5a2900", "#672f00", "#ee9c18"], ["#ffe08a", "#ff7a3c"]),
    "music": (["#4a0a3a", "#97104e", "#f0446f"], ["#ffb35c", "#8a3cff"]),
}


def ground(app):
    colors, lights = GROUNDS[app]
    stops = "".join(f'<stop offset="{at}" stop-color="{color}"/>'
                    for at, color in zip((0, 0.6, 1), colors))
    waves = "".join(
        f'<path d="M{x} 640C{x + 160} {y} {x + 420} {y + 190} {x + 640} {y - 60}S1500 {y - 260} '
        f'1700 {y - 190}V640Z" fill="#ffffff" opacity="{strength}"/>'
        for x, y, strength in ((430, 520, 0.05), (640, 560, 0.06), (860, 600, 0.07)))
    return f"""<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0.35">{stops}</linearGradient>
<filter id="soft" x="-80%" y="-80%" width="260%" height="260%">
  <feGaussianBlur stdDeviation="90"/></filter></defs>
<rect width="1600" height="640" fill="url(#g)"/>
<g filter="url(#soft)"><circle cx="1330" cy="90" r="190" fill="{lights[0]}" opacity="0.55"/>
<circle cx="1110" cy="610" r="170" fill="{lights[1]}" opacity="0.35"/></g>{waves}"""


def embedded(picture):
    kept = io.BytesIO()
    picture.convert("RGBA").save(kept, "PNG")
    return "data:image/png;base64," + base64.b64encode(kept.getvalue()).decode()


def art(app, shots):
    """Two screens of the app, one behind the other, and its icon."""
    screens = [embedded(Image.open(shot)) for shot in shots]
    behind, front = screens
    return page_drawn(f"""<style>
body {{ margin: 0; width: 720px; height: 640px; overflow: hidden; position: relative; }}
.screen {{ position: absolute; width: 300px; height: 551px; border-radius: 40px;
  border: 9px solid #10121a; background-size: cover; box-shadow: 0 26px 50px #00000070,
  inset 0 0 0 2px #ffffff22; }}
.behind {{ left: 110px; top: 96px; transform: rotate(-9deg); background-image: url({behind}); }}
.front {{ left: 334px; top: 52px; transform: rotate(7deg); background-image: url({front}); }}
svg {{ position: absolute; left: 44px; top: 408px; width: 148px; height: 148px;
  filter: drop-shadow(0 14px 22px #00000066); transform: rotate(-6deg); }}
</style><div class="screen behind"></div><div class="screen front"></div>
<svg viewBox="0 0 512 512" xmlns="http://www.w3.org/2000/svg">{icon(app)}</svg>""", *ART, 2) \
        .resize(ART, Image.LANCZOS)
