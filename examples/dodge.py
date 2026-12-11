import random
from dataclasses import dataclass
import liqit

P_Y = 110
P_W = 10
P_H = 4
P_C = 4
B_COLORS = [3, 5, 6, 7]
SPAWN_INTERVAL = 15


def hit(b, px, py, pw, ph):
    cx = min(max(b.x, px), px + pw - 1)
    cy = min(max(b.y, py), py + ph - 1)
    dx = b.x - cx
    dy = b.y - cy
    return dx**2 + dy**2 < b.r**2


class Main:
    def __init__(self) -> None:
        self.reset()

    def reset(self):
        self.frame = 0
        self.gameover = False
        self.px = (liqit.W - P_W) // 2
        self.pv = 2
        self.balls = list()

    def update(self):
        if self.gameover:
            if liqit.btnp(liqit.BTN_Z):
                self.reset()
            return

        # Move the balls
        self.frame += 1
        if self.frame % SPAWN_INTERVAL == 0:
            bx = random.randint(0, liqit.W)
            br = random.randint(1, 5)
            bv = random.randint(1, 5)
            self.balls.append(Ball(bx, -br, br, bv, random.choice(B_COLORS)))
        for b in self.balls:
            b.update()
        self.balls = [b for b in self.balls if b.y - b.r < liqit.H]

        # Move the player
        if liqit.btn(liqit.BTN_LEFT):
            self.px -= self.pv
            if self.px < 0:
                self.px = 0
        if liqit.btn(liqit.BTN_RIGHT):
            self.px += self.pv
            if self.px + P_W > liqit.W:
                self.px = liqit.W - P_W

        # Check for collisions
        for b in self.balls:
            if hit(b, self.px, P_Y, P_W, P_H):
                self.gameover = True
                break

    def draw(self):
        liqit.cls(1 if not self.gameover else 2)
        for b in self.balls:
            liqit.circ(b.x, b.y, b.r, b.c, fill=True)
        liqit.box(self.px, P_Y, P_W, P_H, P_C, fill=True)
        if self.gameover:
            liqit.text(47, 55, "GAME OVER", 7)
            liqit.text(32, 65, "PRESS Z TO RESET", 7)


@dataclass
class Ball:
    x: int
    y: int
    r: int
    v: int
    c: int

    def update(self):
        self.y += self.v


liqit.run(Main(), title="Dodge Game")
