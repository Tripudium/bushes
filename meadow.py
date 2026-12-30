"""Drawing and animation for bushes.py. The game rules live in bushes.py."""

import math
import random
from pathlib import Path

import pygame

import landscape
import sprites
from landscape import WIDTH, HEIGHT, GROUND

INK = "#28213e"
CREAM = "#fff4d2"
GOLD = "#ffcc43"

# Each pair of digits is one column of a tiny letter, read from the top.
LETTERS = {
    "A": "7e0909097e", "B": "7f49494936", "C": "3e41414122", "D": "7f4141221c",
    "E": "7f49494941", "F": "7f09090901", "G": "3e41495172", "H": "7f0808087f",
    "I": "417f41", "J": "2040413f01", "K": "7f08142241", "L": "7f40404040",
    "M": "7f0204027f", "N": "7f0408107f", "O": "3e4141413e", "P": "7f09090906",
    "Q": "3e4151215e", "R": "7f09192946", "S": "2649494932", "T": "01017f0101",
    "U": "3f4040403f", "V": "1f2040201f", "W": "7f2010207f", "X": "6314081463",
    "Y": "0304780403", "Z": "6151494543", "0": "3e5149453e", "1": "427f40",
    "2": "6249515146", "3": "2241494936", "4": "1814127f10", "5": "2f49494931",
    "6": "3e49494932", "7": "0161190503", "8": "3649494936", "9": "264949493e",
    "/": "60180601", "!": "5f", " ": "0000", "←": "081c2a0808", "→": "08082a1c08",
    "↑": "04027f0204",
}


def label(screen, text, x, y, colour=CREAM, centre=False):
    if centre:
        x -= sum(len(LETTERS[c]) // 2 + 1 for c in text) // 2
    for character in text:
        for column in bytes.fromhex(LETTERS[character]):
            for row in range(7):
                if column & (1 << row):
                    screen.set_at((x, y + row), colour)
            x += 1
        x += 1


def panel(screen, x, y, w, h):
    pygame.draw.rect(screen, INK, (x, y+2, w, h), border_radius=5)
    pygame.draw.rect(screen, CREAM, (x, y, w, h), border_radius=5)
    pygame.draw.rect(screen, INK, (x+1, y+1, w-2, h-2), border_radius=4)


def controls():
    bar = pygame.Surface((WIDTH, 21))
    bar.fill(INK)
    for x, key, action in [(32, "↑", "JUMP"), (117, "SPACE", "FIRE"), (228, "R", "RESTART")]:
        width = 6 * len(key) + 7
        pygame.draw.rect(bar, "#b49088", (x, 4, width, 14), border_radius=3)
        pygame.draw.rect(bar, CREAM, (x, 4, width, 12), border_radius=3)
        label(bar, key, x + width//2, 6, INK, True)
        label(bar, action, x + width + 5, 7)
    return bar


def score_panel(stars):
    width = max(41, 28 + 6 * len(str(stars)))
    box = pygame.Surface((width, 21), pygame.SRCALPHA)
    panel(box, 0, 0, width, 19)
    box.blit(sprites.STAR, (5, 4))
    label(box, str(stars), (width + 15)//2, 6, centre=True)
    return box


def speed_panel(progress):
    box = pygame.Surface((86, 21), pygame.SRCALPHA)
    panel(box, 0, 0, 86, 19)
    label(box, "SPEED", 6, 6)
    for i in range(8):
        colour = GOLD if i <= progress * 7 else "#534a67"
        pygame.draw.rect(box, colour, (40 + 5*i, 12-i, 4, 3+i))
    return box


def hint_panel(obstacle):
    text = "↑ JUMP" if obstacle == "rock" else "SPACE TO FIRE"
    width = len(text) * 6 + 9
    box = pygame.Surface((width, 17), pygame.SRCALPHA)
    panel(box, 0, 0, width, 15)
    label(box, text, width//2, 4, GOLD, True)
    return box


def crash_panel(obstacle, stars, best):
    box = pygame.Surface((172, 63), pygame.SRCALPHA)
    panel(box, 0, 0, 172, 61)
    label(box, "CRASH!", 86, 7, GOLD, True)
    tip = "JUMP OVER ROCKS" if obstacle == "rock" else "BLAST BUSHES WITH SPACE"
    label(box, tip, 86, 19, centre=True)
    label(box, f"STARS {stars}    BEST {best}", 86, 33, "#8bdfcb", True)
    label(box, "PRESS R TO TRY AGAIN", 86, 47, GOLD, True)
    return box


class Meadow:
    def __init__(self):
        self.window = pygame.display.set_mode((WIDTH * 3, HEIGHT * 3))
        pygame.display.set_caption("Exploding Bushes")
        pygame.display.set_icon(sprites.COCKAPOO)
        self.screen = pygame.Surface((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.sky = landscape.sky()
        self.layers = [(landscape.hills(), 6), (landscape.woods(), 3), (landscape.trail(), 1)]
        self.bush = landscape.bramble()
        self.dog_frames = {step: sprites.dog_frame(step, 1) for step in (-2, 0, 2)}
        folder = Path(__file__).resolve().parent / "assets" / "squirrel"
        self.squirrel_frames = {
            "stretch": pygame.image.load(folder / "squirrel.png").convert_alpha(),
            "tuck": pygame.image.load(folder / "tuck.png").convert_alpha(),
            "wait": pygame.image.load(folder / "wait.png").convert_alpha(),
        }
        self.controls = controls()
        self.effects = []
        self.frame = 0

    def burst(self, x, obstacle):
        self.effects.append((x, obstacle, self.frame))

    def draw_burst(self, x, obstacle, age):
        # The same random numbers each frame keep each leaf on its own path.
        rng = random.Random(23)
        if obstacle == "bush":
            y = GROUND - 20
            if age < 14:
                for i in range(9):
                    angle = math.tau * i / 9
                    centre = x + int(age*2*math.cos(angle)), y + int(age*2*math.sin(angle))
                    for radius, colour in [(14, "#ef5434"), (11, GOLD), (8, CREAM)]:
                        pygame.draw.circle(self.screen, colour, centre, max(0, radius-age))
            for i in range(39):
                u = x + int(rng.uniform(-2.6, 2.6) * age)
                v = y + int(rng.uniform(-3.5, 0.4) * age + 0.09 * age**2)
                colour = rng.choice(["#13594b", "#76d821", "#e63454", GOLD, "#38a652"])
                if v < GROUND:
                    slope = round(2 * math.sin(i + age / 3))
                    pygame.draw.line(self.screen, colour, (u-1, v), (u+1, v+slope), 2)
        self.screen.blit(sprites.STAR, (x-5, GROUND-27-age))
        for i in range(10):
            angle = i * math.tau / 10
            u = x + int(math.cos(angle) * age)
            v = GROUND - 20 - age + int(math.sin(angle) * age * 0.7)
            if (age + i) % 6 < 4:
                pygame.draw.line(self.screen, CREAM, (u-1, v), (u+1, v))
                pygame.draw.line(self.screen, GOLD, (u, v-2), (u, v+2))

    def draw(self, run, best):
        if not run.crashed:
            self.frame += 1
        screen = self.screen
        camera = max(0, round(run.x) - 75)
        hero = round(run.x) - camera
        target = run.obstacle_x - camera

        screen.blit(self.sky, (0, 0))
        for layer, distance in self.layers:
            offset = (camera // distance) % WIDTH
            screen.blit(layer, (-offset, 0))
            screen.blit(layer, (WIDTH-offset, 0))
        screen.blit(sprites.SIGN, (14-camera, GROUND-17))

        runner = run.squirrel
        animal = self.squirrel_frames[runner.pose()]
        sx = round(runner.x) - camera
        pygame.draw.ellipse(screen, "#477043", (sx-7, GROUND-1, 14, 2))
        screen.blit(animal, animal.get_rect(midbottom=(sx, GROUND - runner.height)))

        image = sprites.ROCK if run.obstacle == "rock" else self.bush
        screen.blit(image, image.get_rect(midbottom=(target, GROUND)))
        if run.show_hint():
            hint = hint_panel(run.obstacle)
            screen.blit(hint, hint.get_rect(midtop=(target, 140)))

        pygame.draw.ellipse(screen, "#477043", (hero-11, GROUND-2, 22, 4))
        step = (0, 2, 0, -2)[int(run.x // 10) % 4]
        dog = self.dog_frames[2 if run.height > 0 else step]
        screen.blit(dog, dog.get_rect(midbottom=(hero, GROUND - round(run.height))))
        if run.ball_x is not None:
            bx, by = round(run.ball_x)-camera, GROUND-round(run.ball_height)
            pygame.draw.circle(screen, INK, (bx, by), 4)
            pygame.draw.circle(screen, "#655774", (bx, by), 3)
            pygame.draw.circle(screen, CREAM, (bx-1, by-1), 1)

        self.effects = [effect for effect in self.effects if self.frame - effect[2] < 42]
        for centre, kind, start in self.effects:
            self.draw_burst(centre-camera, kind, self.frame-start)

        screen.blit(score_panel(run.stars), (8, 8))
        screen.blit(speed_panel(run.speed_progress()), (226, 8))
        screen.blit(self.controls, (0, HEIGHT-21))
        if run.crashed:
            screen.blit(crash_panel(run.obstacle, run.stars, best), (74, 30))

        pygame.transform.scale(screen, self.window.get_size(), self.window)
        pygame.display.flip()
        self.clock.tick(60)
