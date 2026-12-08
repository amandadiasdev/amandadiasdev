# Recoloring the generated Pac-Man SVGs, turning GitHub's green levels into the snake's cyan and the cyan ghost into pink so it stands out on the grid.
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
CYAN_GHOST = (0x00, 0xFF, 0xFF)
PINK_GHOST = (0xFF, 0x79, 0xC6)


def repaint_cyan_ghost(match):
    """Returns the embedded PNG as base64 with its cyan pixels painted pink."""
    image = Image.open(io.BytesIO(base64.b64decode(match.group(1)))).convert("RGBA")
    image.putdata(
        [
            (
                PINK_GHOST + (alpha,)
                if (red, green, blue) == CYAN_GHOST
                else (red, green, blue, alpha)
            )
            for red, green, blue, alpha in image.get_flattened_data()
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
    svg = re.sub(r"data:image/png;base64,([A-Za-z0-9+/=]+)", repaint_cyan_ghost, svg)
    open(path, "w", encoding="utf-8").write(svg)
