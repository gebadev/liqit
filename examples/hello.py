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
