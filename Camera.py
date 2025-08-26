import pygame
from pygame.math import Vector2

class Camera:
    def __init__(self, w, h):
        # self.w, self.h = w, h
        self.SCREEN_W = w
        self.SCREEN_H = h
        self.pos = Vector2(0, 0)  # camera center in world coords

    def apply(self, rect):
        """Convert a world-space rect into screen-space rect."""
        return pygame.Rect(
            rect.x - self.pos.x + self.SCREEN_W // 2,
            rect.y - self.pos.y + self.SCREEN_H // 2,
            rect.w, rect.h
        )

    def world_to_screen(self, pos):
        """Convert a world-space vector into screen coords."""
        return Vector2(
            pos.x - self.pos.x + self.SCREEN_W // 2,
            pos.y - self.pos.y + self.SCREEN_H // 2
        )

    def update(self, target_pos):
        """Always center camera on target."""
        self.pos.xy = target_pos
