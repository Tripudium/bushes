"""Exploding Bushes. Run this file, then try changing one number at a time."""

import random

import pygame

from meadow import Meadow
from squirrel import Squirrel

# Speeds are measured in pixels per frame. There are 60 frames per second.
START_SPEED = 1.25
TOP_SPEED = 5
ACCELERATION = 0.0007
JUMP_SPEED = 2.5
GRAVITY = 0.09
BALL_SPEED = 7

# Shuffle a fresh batch whenever Luna clears the last obstacle in this list.
TRAIL = ["rock", "bush", "rock", "bush", "rock"]


class Run:
    def __init__(self):
        self.x = 56
        self.speed = START_SPEED
        self.height = 0
        self.jump_speed = 0
        self.ball_x = None       # None means the cannon is ready
        self.ball_height = 0
        self.stars = 0
        self.crashed = False
        self.squirrel = Squirrel()
        self.obstacles = []
        self.obstacle_x = 270
        self.obstacle = self.next_obstacle()

    def next_obstacle(self):
        if not self.obstacles:
            self.obstacles = TRAIL.copy()
            random.shuffle(self.obstacles)
        return self.obstacles.pop()

    def jump(self):
        if self.height == 0 and not self.crashed:
            self.jump_speed = JUMP_SPEED

    def fire(self):
        if self.ball_x is None and not self.crashed:
            self.ball_x = self.x + 15
            self.ball_height = self.height + 12

    def speed_progress(self):
        if TOP_SPEED <= START_SPEED:
            return 1
        return (self.speed - START_SPEED) / (TOP_SPEED - START_SPEED)

    def show_hint(self):
        if self.crashed or self.height > 0:
            return False
        gap = self.obstacle_x - self.x
        if self.obstacle == "rock":
            # Leave room for Luna's back paws to pass before she lands.
            return gap + 15 <= 50 * self.speed
        return gap <= 135 and self.ball_x is None

    def advance(self):
        """Move one frame. Return the position and kind of any cleared obstacle."""
        if self.crashed:
            return

        self.x += self.speed
        self.squirrel.update(self.x, self.speed, self.obstacle, self.obstacle_x, self.ball_x)
        self.speed = min(TOP_SPEED, self.speed + ACCELERATION)

        # Gravity slows Luna down on the way up and pulls her back down.
        self.height += self.jump_speed
        self.jump_speed -= GRAVITY
        if self.height <= 0:
            self.height = 0
            self.jump_speed = 0

        if self.ball_x is not None:
            self.ball_x += BALL_SPEED
            if self.ball_x > self.x + 245:
                self.ball_x = None

        gap = self.obstacle_x - self.x
        if self.obstacle == "rock":
            if abs(gap) < 15 and self.height < 11:
                self.crashed = True
            cleared = gap <= -15
        else:
            # A last-second shot can clear the bush before Luna hits it.
            cleared = (self.ball_x is not None and self.ball_height <= 40
                       and abs(self.ball_x - self.obstacle_x) <= 24)
            if not cleared and gap <= 31:
                self.crashed = True

        if cleared:
            previous = (self.obstacle_x, self.obstacle)
            self.stars += 1
            self.ball_x = None
            # At high speeds, give Luna time to land and react after a rock.
            spacing = 240
            if self.obstacle == "rock":
                spacing = max(spacing, round(75 * self.speed))
            self.obstacle_x += spacing + random.randint(0, 45)
            self.obstacle = self.next_obstacle()
            return previous


def main():
    pygame.init()
    meadow = Meadow()
    run = Run()
    best = 0
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    return
                if event.key == pygame.K_r:
                    run = Run()
                    meadow.effects.clear()
                elif event.key == pygame.K_UP:
                    run.jump()
                elif event.key == pygame.K_SPACE:
                    run.fire()

        cleared = run.advance()
        if cleared:
            meadow.burst(*cleared)
        best = max(best, run.stars)
        meadow.draw(run, best)


if __name__ == "__main__":
    main()
