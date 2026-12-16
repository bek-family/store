"""The demo data the screenshots are taken with, made in a folder of its
own: the shared files a phone would have (photos, songs, documents). What
is drawn is in `scenes.py`; the songs are a quiet tone as long as a song."""
import subprocess
from pathlib import Path

from PIL import Image

from chrome import drawn
from scenes import COVERS, PHOTOS, cover

PHOTO = (900, 1200)
# When each photo was taken, as a camera names it: the demo's today is 10
# November 2026. The names' order is the gallery's, the newest first.
TAKEN = ["20261110_084512", "20261110_071030", "20261109_183322", "20261109_164108",
         "20261109_120455", "20261109_113020", "20261107_173741", "20261107_152206",
         "20261106_101533", "20261106_094810"]
# Title, artist, album, length in seconds, the cover's number.
SONGS = [
    ("Tong shamoli", "Navo", "Bahor", 214, 0),
    ("Yulduzlar", "Lola", "Samo", 187, 1),
    ("Chorvoq", "Navo", "Bahor", 242, 2),
    ("Registon", "Ipak trio", "Ipak yoʻli", 263, 3),
    ("Kuz", "Lola", "Samo", 201, 4),
    ("Tungi shahar", "Anor", "Chiroqlar", 228, 5),
    ("Gullar", "Ipak trio", "Ipak yoʻli", 176, 6),
    ("Karvon", "Ipak trio", "Ipak yoʻli", 305, 3),
]


def photos(folder):
    folder.mkdir(parents=True, exist_ok=True)
    for scene, taken in zip(PHOTOS, TAKEN):
        file = folder / f"IMG_{taken}.jpg"
        if not file.exists():
            drawn(scene(*PHOTO), *PHOTO).convert("RGB").save(file, quality=90)


def covers(folder):
    folder.mkdir(parents=True, exist_ok=True)
    for number in range(COVERS):
        file = folder / f"{number}.jpg"
        if not file.exists():
            drawn(cover(number), 600, 600).convert("RGB").save(file, quality=88)
    return folder


def songs(folder, pictures):
    folder.mkdir(parents=True, exist_ok=True)
    for title, artist, album, seconds, number in SONGS:
        file = folder / f"{title}.mp3"
        if file.exists():
            continue
        subprocess.run(
            ["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
             f"sine=frequency=220:duration={seconds}:sample_rate=22050", "-i",
             pictures / f"{number}.jpg", "-map", "0:a", "-map", "1:v", "-c:v", "copy",
             "-b:a", "32k", "-id3v2_version", "3", "-metadata", f"title={title}",
             "-metadata", f"artist={artist}", "-metadata", f"album={album}",
             "-disposition:v", "attached_pic", file], check=True)


def shared(folder, documents):
    """The shared folders of a phone in `folder`, with `documents` (name and
    text) among them."""
    folder = Path(folder)
    photos(folder / "Pictures")
    songs(folder / "Music", covers(folder.parent / "covers"))
    for name in ("Documents", "Download", "Movies"):
        (folder / name).mkdir(exist_ok=True)
    for name, text in documents:
        (folder / "Documents" / name).write_text(text)
    return folder


if __name__ == "__main__":
    import sys
    made = shared(sys.argv[1], [])
    side = Image.new("RGB", (5 * 260, 2 * 350))
    for at, file in enumerate(sorted((made / "Pictures").glob("*.jpg"), reverse=True)):
        side.paste(Image.open(file).resize((255, 340)), ((at % 5) * 260, (at // 5) * 350))
    side.save(sys.argv[2])
