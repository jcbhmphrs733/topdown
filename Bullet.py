import pygame
from pygame import Vector2

class Bullet:
    def __init__(self, pos, vel):
        self.pos = Vector2(pos)
        self.vel = Vector2(vel)
        self.size = 6
        self.rect = pygame.Rect(self.pos.x, self.pos.y, self.size, self.size)
        self.alive = True
    def update(self, dt, obstacles):
        self.pos += self.vel * dt
        self.rect.center = self.pos
        # collide with obstacles -> die
        for o in obstacles:
            if self.rect.colliderect(o):
                self.alive = False
                return
        # simple world bounds kill (large bounds)
        if abs(self.pos.x) > 5000 or abs(self.pos.y) > 5000:
            self.alive = False
    def draw(self, surf, cam):
        r = pygame.Rect(0,0,self.size,self.size)
        r.center = (self.pos.x, self.pos.y)
        pygame.draw.rect(surf, (240,200,50), cam.apply(r))