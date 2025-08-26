import pygame
from pygame import Vector2

ENEMY_SPEED = 120

class Enemy:
    def __init__(self, pos):
        self.pos = Vector2(pos)
        self.size = 26
        self.rect = pygame.Rect(self.pos.x, self.pos.y, self.size, self.size)
        self.color = (200, 60, 60)
        self.health = 30
    def update(self, dt, player, obstacles):
        # simple chase AI
        dirv = player.pos - self.pos
        if dirv.length_squared() > 1:
            vel = dirv.normalize() * ENEMY_SPEED * dt
            self.pos += vel
            self.rect.center = self.pos
            # obstacle collision naive push-back
            for o in obstacles:
                if self.rect.colliderect(o):
                    # back off
                    self.pos -= vel
                    self.rect.center = self.pos
    def draw(self, surf, cam):
        r = pygame.Rect(0,0,self.size,self.size)
        r.center = (self.pos.x, self.pos.y)
        pygame.draw.rect(surf, self.color, cam.apply(r))