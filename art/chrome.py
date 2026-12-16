"""An SVG's picture, as Chrome draws it on nothing (CHROME names it, else
google-chrome): what the store's pictures are drawn with."""
import io
import os
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

CHROME = os.environ.get("CHROME", "google-chrome")


def drawn(svg, width, height, scale=1):
    """`svg`'s elements on a ground `width` by `height`, `scale` pixels of
    the picture each of its own."""
    page = (f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
            f'height="{height}" viewBox="0 0 {width} {height}">{svg}</svg>')
    return page_drawn(page, width, height, scale)


def page_drawn(page, width, height, scale=1, beside=None):
    """An HTML page's picture; `beside` is the folder its files are in."""
    with tempfile.TemporaryDirectory() as folder:
        source, shot = Path(beside or folder, ".drawn.html"), Path(folder, "drawn.png")
        source.write_text(page)
        try:
            subprocess.run(
                [CHROME, "--headless", "--disable-gpu", "--hide-scrollbars",
                 "--allow-file-access-from-files", f"--user-data-dir={folder}/profile",
                 "--default-background-color=00000000", f"--force-device-scale-factor={scale}",
                 f"--window-size={width},{height}", f"--screenshot={shot}", source.as_uri()],
                check=True, capture_output=True)
        finally:
            source.unlink()
        return Image.open(io.BytesIO(shot.read_bytes())).convert("RGBA")
