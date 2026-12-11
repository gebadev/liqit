import math
from typing import Final
from .font import FONT

W: Final = 128
H: Final = 128
FPS: Final = 30

PALETTE: Final = (
    (20, 20, 28),  # 0 black
    (44, 62, 143),  # 1 navy
    (224, 67, 58),  # 2 red
    (240, 138, 46),  # 3 orange
    (63, 163, 77),  # 4 green
    (74, 168, 232),  # 5 light blue
    (245, 213, 71),  # 6 yellow
    (242, 240, 230),  # 7 white
)

BTN_LEFT: Final = 0
BTN_RIGHT: Final = 1
BTN_UP: Final = 2
BTN_DOWN: Final = 3
BTN_Z: Final = 4
BTN_X: Final = 5

CHAR_W: Final = 4
CHAR_H: Final = 6

buf: bytearray = bytearray(W * H)

_btns_prev: set[int] = set()
_btns_curr: set[int] = set()


def _to_color(c: int) -> int:
    if not isinstance(c, int):
        raise TypeError(f"color must be an integer, got {type(c).__name__}")
    return c % len(PALETTE)


def _plot_dot(px: int, py: int, c: int) -> None:
    if 0 <= px < W and 0 <= py < H:
        buf[py * W + px] = c


def update_btns(btn_set: set[int]) -> None:
    global _btns_prev, _btns_curr
    _btns_prev = _btns_curr
    _btns_curr = btn_set


def cls(c: int) -> None:
    c = _to_color(c)
    buf[:] = bytes([c]) * (W * H)


def dot(x: float, y: float, c: int) -> None:
    c = _to_color(c)
    x = math.floor(x)
    y = math.floor(y)
    if 0 <= x < W and 0 <= y < H:
        buf[W * y + x] = c


def box(x: float, y: float, w: float, h: float, c: int, fill: bool = False) -> None:
    c = _to_color(c)
    x = math.floor(x)
    y = math.floor(y)
    w = math.floor(w)
    h = math.floor(h)
    if w <= 0 or h <= 0:
        return

    x0 = max(0, x)
    x1 = min(W, x + w)
    y0 = max(0, y)
    y1 = min(H, y + h)

    if fill:
        for yy in range(y0, y1):
            for xx in range(x0, x1):
                buf[yy * W + xx] = c
    else:
        lower = y + h - 1
        right = x + w - 1
        for xx in range(x0, x1):
            if 0 <= y < H:
                buf[y * W + xx] = c
            if 0 <= lower < H:
                buf[lower * W + xx] = c
        for yy in range(y0, y1):
            if 0 <= x < W:
                buf[yy * W + x] = c
            if 0 <= right < W:
                buf[yy * W + right] = c


def circ(x: float, y: float, r: float, c: int, fill: bool = False) -> None:
    c = _to_color(c)
    x = math.floor(x)
    y = math.floor(y)
    r = math.floor(r)
    if r < 0:
        return

    x0 = max(0, x - r)
    x1 = min(W, x + r + 1)
    y0 = max(0, y - r)
    y1 = min(H, y + r + 1)

    if fill:
        for yy in range(y0, y1):
            dy = yy - y
            for xx in range(x0, x1):
                dx = xx - x
                # Test against a radius of r + 0.5 so that no 1-dot bump sticks out
                # at the top, bottom, left and right edges of the circle.
                # Adding 0.5 (half a pixel) widens the area near the edges and gives a smoother circle.
                # (r + 0.5)**2 = r**2 + r + 0.25, but dx and dy are integers,
                # so the left side is an integer and the 0.25 does not change the result.
                # So we use r**2 + r.
                if dy**2 + dx**2 <= r**2 + r:
                    buf[yy * W + xx] = c
    else:
        yy = y - r
        for xx in range(x, x + r + 1):
            dx = xx - x
            if dx**2 + (yy - y) ** 2 > r**2 + r:
                # Move down one row (down is the positive direction)
                yy += 1
            dy = yy - y
            # Stop once the offset to the right (dx) exceeds the distance up (-dy): we have passed 45 degrees
            if -dy < dx:
                break

            _plot_dot((x + dx), (y + dy), c)
            _plot_dot((x - dx), (y + dy), c)
            _plot_dot((x - dx), (y - dy), c)
            _plot_dot((x + dx), (y - dy), c)
            _plot_dot((x + dy), (y + dx), c)
            _plot_dot((x - dy), (y + dx), c)
            _plot_dot((x - dy), (y - dx), c)
            _plot_dot((x + dy), (y - dx), c)


def text(x: float, y: float, s: object, c: int) -> None:
    c = _to_color(c)
    x = math.floor(x)
    y = math.floor(y)
    for i, ch in enumerate(str(s).upper()):
        glyph = FONT.get(ch)
        if glyph is None:
            continue
        ox = x + i * CHAR_W
        for gy, row in enumerate(glyph):
            for gx, p in enumerate(row):
                if p != "#":
                    continue
                px = ox + gx
                py = y + gy
                _plot_dot(px, py, c)


def btn(b: int) -> bool:
    return b in _btns_curr


def btnp(b: int) -> bool:
    return b in _btns_curr and b not in _btns_prev


def to_rgb(bf: bytes | bytearray) -> bytes:
    rgb = bytearray(W * H * 3)
    for i, c in enumerate(bf):
        rgb[i * 3 : i * 3 + 3] = bytes(PALETTE[c])
    return bytes(rgb)
