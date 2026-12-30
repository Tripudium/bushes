"""Hold the right arrow to chase the squirrel. Press Esc to quit."""

from pathlib import Path

import pygame

pygame.init()
window = pygame.display.set_mode((960, 540))
pygame.display.set_caption("Exploding Bushes | Hold the right arrow to chase the squirrel")
clock = pygame.time.Clock()
assets = Path(__file__).resolve().parents[1] / "assets"


def load(name):
    return pygame.image.load(assets / name).convert_alpha()


sky = load("landscape/01-sky.png")
hills = load("landscape/02-hills.png")
woods = load("landscape/03-woods.png")
trail = load("landscape/04-trail.png")
title = load("interface/title.png")
squirrel = load("squirrel/squirrel.png")
stand = load("cockapoo/stand-right.png")
step1 = load("cockapoo/step-1-right.png")
step2 = load("cockapoo/step-2-right.png")
walk = [stand, step1, stand, step2]

dog_x = 40
squirrel_x = 185
fleeing = False
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_ESCAPE]:
        break

    dog = stand
    if keys[pygame.K_RIGHT]:
        dog_x += 2
        dog = walk[(dog_x // 10) % 4]

    # Try changing 90. How close can the dog get before the squirrel runs?
    if squirrel_x - dog_x < 90:
        fleeing = True
    elif squirrel_x - dog_x > 135:
        fleeing = False

    hop = 0
    if fleeing:
        squirrel_x += 3
        hop = (0, 4, 7, 4)[(squirrel_x // 9) % 4]

    # Follow the dog. Distant hills move more slowly than the trail.
    camera = max(0, dog_x - 90)
    screen = sky.copy()
    for layer, distance in [(hills, 6), (woods, 3), (trail, 1)]:
        offset = (camera // distance) % 320
        screen.blit(layer, (-offset, 0))
        screen.blit(layer, (320 - offset, 0))
    screen.blit(dog, dog.get_rect(midbottom=(dog_x - camera, 136)))
    screen.blit(squirrel, squirrel.get_rect(midbottom=(squirrel_x - camera, 136 - hop)))
    screen.blit(title, title.get_rect(center=(160, 169)))
    pygame.transform.scale(screen, window.get_size(), window)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
