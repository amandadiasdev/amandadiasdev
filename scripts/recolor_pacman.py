# Recoloring the generated Pac-Man SVGs, turning GitHub's green levels into the snake's cyan and the cyan and blue ghosts into lime so they stand out on the grid.
import base64
import io
import re
import sys

from PIL import Image

GRID_COLORS_BY_FILE = {
    "pacman-contribution-graph.svg": {
        "#9be9a8": "#a5f3fc",
        "#40c463": "#67e8f9",
        "#30a14e": "#22d3ee",
        "#216e39": "#0891b2",
    },
    "pacman-contribution-graph-dark.svg": {
        "#0e4429": "#164e63",
        "#006d32": "#0e7490",
        "#26a641": "#06b6d4",
        "#39d353": "#67e8f9",
    },
}
LIME = (0xA3, 0xE6, 0x35)
PURPLE = (0xA8, 0x55, 0xF7)
MINIMUM_BODY_PIXELS = 50


def repaint_blue_ghosts(match):
    """Returns the embedded PNG as base64, with a cyan ghost painted lime and a blue ghost painted purple.

    A pixel counts as blue when it has almost no red and a lot of blue, which covers
    both ghosts and their anti-aliased edges. The other ghosts also have a few blue
    pupil pixels, so an image is repainted only when its blue pixels form a whole body.
    The cyan body has a lot of green and the blue body has little, which tells them apart.
    """
    image = Image.open(io.BytesIO(base64.b64decode(match.group(1)))).convert("RGBA")
    pixels = image.get_flattened_data()
    body = [pixel[0] < 40 and pixel[2] > 200 for pixel in pixels]
    body_greens = [pixel[1] for pixel, in_body in zip(pixels, body) if in_body]
    if len(body_greens) < MINIMUM_BODY_PIXELS:
        return match.group(0)
    new_color = LIME if sum(body_greens) / len(body_greens) > 150 else PURPLE
    image.putdata(
        [
            new_color + (pixel[3],) if in_body else pixel
            for pixel, in_body in zip(pixels, body)
        ]
    )
    png_bytes = io.BytesIO()
    image.save(png_bytes, format="PNG")
    return "data:image/png;base64," + base64.b64encode(png_bytes.getvalue()).decode()


# Rewriting each SVG in place, first the grid colors and then every embedded ghost image.
folder = sys.argv[1] if len(sys.argv) > 1 else "dist"
for file_name, grid_colors in GRID_COLORS_BY_FILE.items():
    path = f"{folder}/{file_name}"
    svg = open(path, encoding="utf-8").read()
    for green_color, cyan_color in grid_colors.items():
        svg = re.sub(green_color, cyan_color, svg, flags=re.IGNORECASE)
    svg = re.sub(r"data:image/png;base64,([A-Za-z0-9+/=]+)", repaint_blue_ghosts, svg)
    open(path, "w", encoding="utf-8").write(svg)
