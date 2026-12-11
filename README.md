# Liqit

A simple game engine for Python, inspired by [PICO-8](https://www.lexaloffle.com/pico-8.php) and [Pyxel](https://github.com/kitao/pyxel), with an even smaller set of features.

## Requirements

- Python 3.12 or later
- OpenGL 3.3 or later
- Windows / macOS / Linux

## Usage

Add Liqit to your game project with [uv](https://docs.astral.sh/uv/).

```sh
uv init mygame
cd mygame
uv add git+https://github.com/gebadev/liqit
```

Write the following code in a Python file (`main.py` here).

```python
import liqit


class Game:
    def __init__(self):
        self.x = 64

    def update(self):
        if liqit.btn(liqit.BTN_LEFT):
            self.x -= 1
        if liqit.btn(liqit.BTN_RIGHT):
            self.x += 1

    def draw(self):
        liqit.cls(0)
        liqit.text(4, 4, "HELLO, LIQIT!", 7)
        liqit.circ(self.x, 64, 8, 5, fill=True)


liqit.run(Game(), title="My Game")
```

Run the file, and the Left and Right arrow keys move the circle. Press Esc or close the window to quit.

```sh
uv run main.py
```

## Reference

### Basics

| Item        | Details                                                     |
| ----------- | ----------------------------------------------------------- |
| Screen size | 128 x 128 pixels (scaled up by a whole number)              |
| Coordinates | Origin (0, 0) is the top left; x grows right, y grows down  |
| Colors      | A fixed palette of 8 colors                                 |
| Input       | Arrow keys and the Z / X buttons (keyboard only)            |
| Frame rate  | 30 FPS                                                      |
| Drawing     | Dots, rectangles, circles and text                          |

### Color palette

Colors are given as numbers from `0` to `7`. Other integers wrap around (for example, `8` is `0` and `-1` is `7`). The palette is fixed and cannot be changed.

| Number | Color      | HEX       | RGB             |
| ------ | ---------- | --------- | --------------- |
| 0      | Black      | `#14141C` | (20, 20, 28)    |
| 1      | Navy       | `#2C3E8F` | (44, 62, 143)   |
| 2      | Red        | `#E0433A` | (224, 67, 58)   |
| 3      | Orange     | `#F08A2E` | (240, 138, 46)  |
| 4      | Green      | `#3FA34D` | (63, 163, 77)   |
| 5      | Light blue | `#4AA8E8` | (74, 168, 232)  |
| 6      | Yellow     | `#F5D547` | (245, 213, 71)  |
| 7      | White      | `#F2F0E6` | (242, 240, 230) |

### Callbacks

Give the object you pass to `run()` the following methods. Do your setup in `__init__()` as usual.

| Method     | Description                                                |
| ---------- | ---------------------------------------------------------- |
| `update()` | Called every frame to read input and update the game state |
| `draw()`   | Called every frame after `update()` to draw                |

### Functions

| Function                           | Description                                              |
| ---------------------------------- | -------------------------------------------------------- |
| `run(app, title="Liqit", scale=5)` | Open a window scaled up `scale` times and start the game |
| `cls(c)`                           | Fill the screen with color `c`                           |
| `dot(x, y, c)`                     | Draw a dot at `(x, y)`                                   |
| `box(x, y, w, h, c, fill=False)`   | Draw a `w` x `h` rectangle with its top-left at `(x, y)` |
| `circ(x, y, r, c, fill=False)`     | Draw a circle of radius `r` centered at `(x, y)`         |
| `text(x, y, s, c)`                 | Draw text `s` with its top-left at `(x, y)`              |
| `btn(b)`                           | Whether button `b` is held down                          |
| `btnp(b)`                          | Whether button `b` was pressed this frame                |

`text()` can draw uppercase letters, digits and symbols. Lowercase letters are drawn as uppercase.

### Constants

| Constant    | Details                       |
| ----------- | ----------------------------- |
| `W` / `H`   | Screen width / height (128)   |
| `BTN_LEFT`  | Left arrow key                |
| `BTN_RIGHT` | Right arrow key               |
| `BTN_UP`    | Up arrow key                  |
| `BTN_DOWN`  | Down arrow key                |
| `BTN_Z`     | Z key                         |
| `BTN_X`     | X key                         |

## Dependencies

| Library                                   | Used for                                     | License      |
| ----------------------------------------- | -------------------------------------------- | ------------ |
| [pyglet](https://pyglet.org/) (>=2.1, <3) | Window, input, screen output                 | BSD-3-Clause |

## Development setup

```sh
git clone https://github.com/gebadev/liqit.git
cd liqit
uv sync
uv run examples/hello.py
```

## License

MIT License
