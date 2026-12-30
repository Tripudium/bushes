"""Hold the right arrow. Can you teach the cockapoo to move left too?"""

import pygame
import sprites

pygame.init()
window = pygame.display.set_mode((640, 300))
clock = pygame.time.Clock()
dog = pygame.transform.scale_by(sprites.dog_frame(0, 1), 4)

x = 100
speed = 3

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT]:
        x += speed
    # Add your new rule here.

    # Keep the dog inside the window.
    x = max(0, min(x, 640 - dog.get_width()))
    window.fill("skyblue")
    pygame.draw.rect(window, "yellowgreen", (0, 220, 640, 80))
    window.blit(dog, (x, 220 - dog.get_height()))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
