import pygame
import random
import sys
import math

WIDTH, HEIGHT = 600, 600
FPS = 60
SPAWN_EVERY_MS = 900
MIN_SPAWN_MS = 350
SPAWN_ACCEL = 0.995

BALLOON_MIN_R, BALLOON_MAX_R = 22, 42
BALLOON_MIN_SPEED, BALLOON_MAX_SPEED = 1.2, 2.6

BALLOON_COLORS = [
    (244, 67, 54),    # red
    (233, 30, 99),    # pink
    (156, 39, 176),   # purple
    (103, 58, 183),   # deep purple
    (63, 81, 181),    # indigo
    (33, 150, 243),   # blue
    (0, 188, 212),    # cyan
    (0, 150, 136),    # teal
    (76, 175, 80),    # green
    (139, 195, 74),   # light green
    (255, 235, 59),   # yellow
    (255, 193, 7),    # amber
    (255, 152, 0),    # orange
]

class Balloon:
    def __init__(self):
        self.r = random.randint(BALLOON_MIN_R, BALLOON_MAX_R)
        self.x = random.randint(self.r +10, WIDTH - self.r - 10 )
        self.y = HEIGHT + self.r + random.randint(10, 60)
        self.speed = random.uniform(BALLOON_MIN_SPEED, BALLOON_MAX_SPEED)
        self.color = random.choice(BALLOON_COLORS)
        self.sway_phase = random.uniform(0, math.tau)
        self.sway_speed = random.uniform(0.0005, 0.015)
        self.sway_amplitude = random.uniform(8, 10)

    def update(self):
        self.y -= self.speed
        self.sway_phase += self.sway_speed
        self.x += math.cos(self.sway_phase)*0.6

    def offscreen(self):
        return self.y + self.r < - 40

    def contains_point(self, px, py):
        return (px  - self.x)**2 + (py - self.y)**2 <= self.r**2
    def draw(self, surf):
        string_len = int(self.r*1.8)
        end_y = int(self.y + self.r + string_len)
        pygame.draw.line(surf, (60,60,60),(int(self.x), self.y + self.r - 5),(int(self.x),end_y), 2)
