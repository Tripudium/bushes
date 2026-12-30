"""The scenery is painted once, then scrolled like the backdrops in a theatre."""

import math
from random import Random

import pygame
from pygame.draw import circle, line, polygon, rect

WIDTH, HEIGHT = 320, 180
GROUND = 136


def sky():
    canvas = pygame.Surface((WIDTH, HEIGHT))
    for y in range(HEIGHT):
        blue = pygame.Color("#48aff2").lerp("#fff5be", min(1, y / 104))
        line(canvas, blue, (0, y), (WIDTH, y))
    for radius, colour in [(21, "#bde7de"), (17, "#fff2af"), (14, "#fffcd7")]:
        circle(canvas, colour, (244, 38), radius)
    for x, y, size in [(34, 52, 10), (110, 28, 7), (172, 61, 6), (296, 45, 11)]:
        for dy, colour in [(3, "#c8e9ef"), (0, "#fffced")]:
            for dx, radius in [(-20, 4), (-11, 7), (0, size + 2), (10, size), (19, 5)]:
                circle(canvas, colour, (x + dx, y + dy - radius // 2), radius)
            rect(canvas, colour, (x - 31, y + dy, 62, 4), border_radius=2)
        line(canvas, "#fffced", (x - 43, y + 10), (x - 10, y + 10))
    for x, y in [(148, 40), (161, 34), (167, 42)]:
        pygame.draw.lines(canvas, "#4482aa", False,
                          [(x-4, y-2), (x-2, y-2), (x, y), (x+2, y-2), (x+4, y-2)])
    return canvas


def pine(canvas, x, y, height, shade, light):
    rect(canvas, shade, (x - 1, y - 12, 3, 13))
    for i in range(3):
        w = height * (i + 4) // 24
        top = y - height + i * height // 5
        base = top + height // 2
        polygon(canvas, shade, [(x, top), (x-w, base), (x, base-2), (x+w, base)])
        polygon(canvas, light, [(x, top), (x-w, base-2), (x-2, base-6), (x, base-4)])


def hills():
    layer = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    rng = Random(7)
    for x, y in [(155, 68), (90, 47), (275, 55), (218, 70)]:
        for peak in [x - WIDTH, x, x + WIDTH]:
            polygon(layer, "#88badd", [(peak-80, 114), (peak, y), (peak+80, 114)])
            polygon(layer, "#6c9ed2", [(peak-11, 114), (peak+2, y+14), (peak, y), (peak+80, 114)])
            polygon(layer, "#ebf9ef", [(peak-18, y+16), (peak, y), (peak+16, y+14),
                                       (peak+5, y+10), (peak+2, y+15), (peak-4, y+10)])
    for x in range(WIDTH):
        y = int(94 + 6 * math.sin(math.tau * x / WIDTH * 3)) - rng.randrange(6)
        line(layer, "#549ba8", (x, y), (x, GROUND))
    for x in range(3, WIDTH, 6):
        pine(layer, x, 111, rng.randint(14, 33), "#408e92", "#52a8a0")
    rect(layer, "#95cd79", (0, 106, WIDTH, 31))
    rect(layer, "#c2e788", (0, 108, WIDTH, 2))
    for i in range(65):
        rect(layer, "#d5ed86", (rng.randrange(WIDTH), rng.randrange(110, 128), rng.randrange(2, 13), 1))
    return layer


def woods():
    layer = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    rng = Random(13)
    for x, h in [(16, 80), (46, 50), (82, 37), (114, 30), (259, 51), (305, 66), (285, 89)]:
        for tree in [x - WIDTH, x, x + WIDTH]:
            pine(layer, tree, 124, h, "#267375", "#358d7d")
    for x in range(0, WIDTH, 3):
        y = int(130 - 7 * math.cos(math.tau * x / WIDTH * 2)) - rng.randrange(4)
        for dx in [0, WIDTH, -WIDTH]:
            circle(layer, "#2e8d68", (x+dx, y), 9)
            circle(layer, "#50ad65", (x+dx, y+3), 9)
    return layer


def trail():
    layer = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    rng = Random(1)
    rect(layer, "#563448", (0, GROUND, WIDTH, 44))
    for x in range(WIDTH):
        y = GROUND + rng.randint(9, 13)
        line(layer, "#a3573f", (x, GROUND), (x, y+4))
        line(layer, "#733d40", (x, GROUND), (x, y))
        line(layer, "#338353", (x, GROUND), (x, y-3))
        line(layer, "#7dbe43", (x, GROUND), (x, y-6))
        line(layer, "#c6e950", (x, GROUND-1), (x, GROUND+1))
        if rng.randrange(4) == 0:
            line(layer, "#9bd943", (x, GROUND-1), (x+1, GROUND-rng.randrange(2, 6)))
    for i in range(120):
        colour = rng.choice(["#864248", "#673c49", "#ad6146"])
        rect(layer, colour, (rng.randrange(WIDTH), rng.randrange(149, 160), rng.randrange(2, 6), 2))
    for x in [6, 33, 35, 84, 96, 98, 131, 157, 161, 225, 263, 281, 305, 308]:
        y = GROUND - rng.randint(4, 9)
        line(layer, "#338353", (x, y), (x, GROUND-1))
        circle(layer, rng.choice(["#fff6c9", "#ffb5c3", "#ffe554"]), (x, y), 2)
        layer.set_at((x, y), "#eb7039")
    return layer


def bramble():
    """Build a big bush from clumps of leaves, then add berries."""
    bush = pygame.Surface((44, 40), pygame.SRCALPHA)
    clumps = [(11, 29, 11), (20, 29, 12), (33, 29, 11),
              (13, 19, 10), (31, 17, 10), (21, 11, 11)]
    rng = Random(42)
    for x, y, r in clumps:
        circle(bush, "#272643", (x, y), r)
    for x, y, r in clumps:
        circle(bush, "#10454a", (x, y), r-1)
        circle(bush, "#15734b", (x, y-2), r-3)
        circle(bush, "#48a036", (x-1, y-4), r-5)
        for i in range(6):
            u, v = x + rng.randint(-6, 5), y + rng.randint(-5, 5)
            colour = "#a1db32" if v < y-2 else "#4db53b"
            line(bush, colour, (u, v), (u+2, v-1), 2)
    for x, y in [(17, 10), (30, 16), (10, 24), (26, 30), (35, 24)]:
        circle(bush, "#482743", (x, y), 3)
        circle(bush, "#fa4360", (x, y-1), 2)
        bush.set_at((x-1, y-2), "#fff590")
    return bush
