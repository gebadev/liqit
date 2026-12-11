from collections.abc import Callable
from typing import Final, Protocol

import pyglet
from pyglet.gl import GL_NEAREST
from pyglet.window import key
from . import core

BTNS: Final[dict[int, int]] = {
    core.BTN_LEFT: key.LEFT,
    core.BTN_RIGHT: key.RIGHT,
    core.BTN_UP: key.UP,
    core.BTN_DOWN: key.DOWN,
    core.BTN_Z: key.Z,
    core.BTN_X: key.X,
}


class App(Protocol):
    """The object passed to run(): it needs update() and draw()."""

    def update(self) -> None: ...

    def draw(self) -> None: ...


class _Runtime:

    def __init__(
        self,
        title: str,
        scale: int,
        update: Callable[[], object],
        draw: Callable[[], object],
    ) -> None:
        self.scale = scale
        self.update = update
        self.draw = draw

        # Set up the screen
        self.window = pyglet.window.Window(
            core.W * scale, core.H * scale, caption=title, resizable=False
        )
        self.texture = pyglet.image.Texture.create(
            core.W, core.H, min_filter=GL_NEAREST, mag_filter=GL_NEAREST
        )
        self.window.push_handlers(on_draw=self.on_draw)

        # Set up the keys
        self.keys = key.KeyStateHandler()
        self.window.push_handlers(self.keys)

    def on_draw(self) -> None:
        self.window.clear()
        rgb = core.to_rgb(core.buf)
        image = pyglet.image.ImageData(core.W, core.H, "RGB", rgb, pitch=-core.W * 3)
        self.texture.blit_into(image, 0, 0, 0)
        self.texture.blit(0, 0, width=core.W * self.scale, height=core.H * self.scale)

    def tick(self, dt: float) -> None:
        # Get the keys being held down
        core.update_btns({btn for btn, keycode in BTNS.items() if self.keys[keycode]})

        # Call the user's update
        self.update()

        # Call the user's draw
        self.draw()

        self.window.draw(dt)


def run(app: App, title: str = "Liqit", scale: int = 5) -> None:
    if not isinstance(scale, int):
        raise TypeError(f"scale must be an integer, got {type(scale).__name__}")
    if scale < 1:
        raise ValueError(f"scale must be 1 or more, got {scale}")
    runtime = _Runtime(title, scale, app.update, app.draw)
    pyglet.clock.schedule_interval(runtime.tick, 1 / core.FPS)
    pyglet.app.run(None)
