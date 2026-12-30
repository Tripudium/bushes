"""Try a PNG with 'uv run sprite_example/show.py my_dog.png'."""

import sys
from pathlib import Path

import pygame

pygame.init()
window = pygame.display.set_mode((720, 360))
pygame.display.set_caption("Sprite practice  |  Hold the left or right arrow to walk")
clock = pygame.time.Clock()


def load_sprite(path):
    image = pygame.image.load(path).convert_alpha()
    # Fit the picture into the dog's space without stretching it.
    box = pygame.Rect(0, 0, 36, 32)
    size = image.get_rect().fit(box).size
    small = pygame.transform.smoothscale(image, size)
    return pygame.transform.scale_by(small, 6)


if len(sys.argv) > 1:
    frames = [load_sprite(path) for path in sys.argv[1:]]
else:
    folder = Path(__file__).parent
    stand = load_sprite(folder / "stand.png")
    step1 = load_sprite(folder / "step1.png")
    step2 = load_sprite(folder / "step2.png")
    frames = [stand, step1, stand, step2]

x = 360
face_left = False
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_ESCAPE]:
        break
    frame = frames[0]
    if keys[pygame.K_LEFT] or keys[pygame.K_RIGHT]:
        face_left = keys[pygame.K_LEFT]
        x += -3 if face_left else 3
        x = max(108, min(x, 612))
        # Show each pose for 150 milliseconds, then go round again.
        frame = frames[(pygame.time.get_ticks() // 150) % len(frames)]

    dog = pygame.transform.flip(frame, face_left, False)
    window.fill("skyblue")
    pygame.draw.rect(window, "yellowgreen", (0, 270, 720, 90))
    window.blit(dog, dog.get_rect(midbottom=(x, 270)))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
