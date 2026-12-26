"""Draws the four tracks, what falls, the gates and the ring."""
import pygame

import classic
from game import DOCK, OVER, POD, READY, ROUND, SORT, SQUARE, TRACKS, Game
from panel import BLACK, RED, WHITE, YELLOW, Panel

CYAN, AMBER, GREEN = (90, 220, 255), (255, 170, 60), (110, 240, 130)
KEYS = "ASDF"
LOOKS = {ROUND: ("dot", CYAN), SQUARE: ("square", AMBER),
         "orb": ("diamond", RED), POD: ("square", GREEN)}
LEFT, WIDE = 330, 180                    # the first track, and the next
BOTTOM, HIGH = 610, 58                   # row 0, and the one above


def place(track: float, height: float) -> tuple[int, int]:
    return round(LEFT + track * WIDE), round(BOTTOM - height * HIGH)


class Tracks(Panel):
    CASE = (30, 36, 84)
    TRIM = (150, 170, 240)

    def draw(self, surface, game: Game) -> None:
        self.numbers(surface, game)
        mode = game.rules.mode
        window = pygame.Rect(LEFT - 90, BOTTOM - HIGH - 28,
                             WIDE * (TRACKS - 1) + 180, 2 * HIGH + 12)
        pygame.draw.rect(surface, YELLOW, window, 2, border_radius=8)
        for track in range(TRACKS):
            if track not in game.rules.tracks:
                continue
            for row in range(8):
                self.light(surface, place(track, row), "off")
            x, y = place(track, 0)
            if mode == SORT and track == game.selected:
                pygame.draw.rect(surface, WHITE, (x - 70, 148, 140, 546), 3,
                                 border_radius=10)
            self.text(surface, KEYS[track], (x, y + 62), 26, YELLOW)
        if mode == SORT:
            for x, way, kind, name in ((140, "left", ROUND, "ROUND"),
                                       (1060, "right", SQUARE, "SQUARE")):
                shape, color = LOOKS[kind]
                self.light(surface, (x, 500), shape, color, 26)
                self.light(surface, (x, 570), way, YELLOW, 14)
                self.text(surface, name, (x, 615), 22)
        if mode == DOCK:
            self.ring(surface, game)
        for thing in game.things:
            shape, color = LOOKS[thing.kind]
            track = thing.track
            if thing.age < 0:            # it goes over to its new track
                part = 1 + thing.age / thing.rise
                track = thing.came_from + (
                    thing.track - thing.came_from) * part
            self.light(surface, place(track, max(-0.6, thing.height)),
                       shape, color, 17)
        if game.state == READY:
            self.text(surface, "PRESS ENTER", (600, 390), 40, YELLOW)
        elif game.state == OVER:
            self.text(surface, "GAME OVER", (600, 390), 48, YELLOW)

    def ring(self, surface, game) -> None:
        x, y = place(game.ring, 0)
        pygame.draw.circle(surface, self.lit(YELLOW), (x, y), 34, 6)
        if not game.rules.ring_rests:
            way = 1 if game.ring > game.ring_before else -1
            self.light(surface, (x + 60 * way, y),
                       "right" if way > 0 else "left", YELLOW, 10)

    def numbers(self, surface, game) -> None:
        r = game.rules
        self.window(surface, (180, 24), "SCORE", f"{game.score:4d}", 26)
        self.window(surface, (450, 24), "IN A ROW", f"{game.combo:3d}", 26)
        self.window(surface, (690, 24), "SPEED", f"{game.speed:2d}", 26)
        if r.count:
            self.window(surface, (960, 24), "LEFT",
                        f"{max(0, r.count - game.done):2d}", 26)
            return
        self.text(surface, "MISSES", (960, 26), 15)
        for number in range(r.misses):
            x = 960 + (number - (r.misses - 1) / 2) * 30
            pygame.draw.circle(
                surface, self.lit(RED) if number < game.misses else BLACK,
                (x, 72), 11)
            pygame.draw.circle(surface, WHITE, (x, 72), 11, 2)

    # ---- the original games ----------------------------------------------
    def original(self, surface, game) -> None:
        """Three columns of nine lights, and three digits."""
        def place(column, row):
            return 600 + (column - 1) * 130, 178 + row * 55

        def lamp(column, row, shape="dot", color=RED, size=20):
            self.light(surface, place(column, row), shape, color, size)

        self.window(surface, (600, 24), "", f"{game.digits:3d}", 28)
        pygame.draw.rect(surface, WHITE, (380, 146, 440, 504), 2)
        line = (178 + 5 * 55 + 178 + 6 * 55) // 2
        pygame.draw.line(surface, RED, (380, line), (820, line), 3)
        self.text(surface, "HIT LINE", (900, line), 18)
        for column in range(classic.COLUMNS):
            for row in range(classic.ROWS):
                lamp(column, row, "off")
        for ball in game.balls:
            lamp(ball["column"], ball["row"])
        if game.coin:
            lamp(game.coin["column"], game.coin["row"], "square", size=17)
        if game.mode == classic.DOCKING and game.state != classic.OVER:
            middle = game.target
            for column, row in ((1, middle - 1), (1, middle + 1),
                                (0, middle), (2, middle)):
                lamp(column, row % classic.ROWS, "ring", YELLOW)
            lamp(1, game.craft, "square", size=15)
        if game.mode is None:
            for column, name in enumerate(classic.MODES):
                lamp(column, 8)
                self.text(surface, name, (600 + (column - 1) * 130, 575),
                          17)
        if game.mode == classic.COINS:
            self.text(surface, "COLUMNS", (250, 300), 20)
            self.text(surface, str(game.columns), (250, 340), 36)
            self.text(surface, "COINS LEFT", (250, 420), 20)
            self.text(surface, str(game.coins_left), (250, 460), 36)
        elif game.mode == classic.DOCKING:
            self.text(surface, "LEVEL", (250, 300), 20)
            self.text(surface, str(game.level), (250, 340), 36)
            self.text(surface, "SPEED", (250, 420), 20)
            self.text(surface, str(game.speed), (250, 460), 36)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (30, 36, 84), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (100, 100, 824, 824), border_radius=80)
    for i, (x, y, color) in enumerate(((230, 260, CYAN), (420, 440, AMBER),
                                       (610, 330, RED), (800, 700, GREEN))):
        for row in range(y - 60, 130, -70):
            pygame.draw.circle(big, [c // 3 for c in color], (x, row), 22)
        if i % 2:
            pygame.draw.rect(big, color, (x - 70, y - 70, 140, 140))
        else:
            pygame.draw.circle(big, color, (x, y), 76)
    pygame.draw.circle(big, YELLOW, (800, 700), 135, 26)
