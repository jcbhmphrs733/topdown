import pygame
from pygame.math import Vector2

PLAYER_SPEED = 150 # pixels / second

class Player:
    def __init__(self, pos, screenW, screenH):
        self.pos = Vector2(pos)
        self.size = 28
        self.rect = pygame.Rect(self.pos.x, self.pos.y, self.size, self.size)
        self.color = (50, 200, 100)
        self.last_shot = -999
        self.health = 100
        self.screenW = screenW
        self.screenH = screenH
        
        
    def update(self, dt, keys, obstacles):
        # --- Handle movement input ---
        move = Vector2(0, 0)
        if keys[pygame.K_w] or keys[pygame.K_UP]:    move.y -= 1
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:  move.y += 1
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:  move.x -= 1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]: move.x += 1

        # Normalize diagonal movement and apply speed
        if move.length_squared() > 0:
            move = move.normalize() * PLAYER_SPEED * dt

        # --- Update player position ---
        self.pos += move
        self.rect.center = self.pos  # Always sync rect center
        # --- Handle collisions ---
        for o in obstacles:
            if self.rect.colliderect(o):
                # Calculate overlap on X and Y
                dx = min(self.rect.right - o.left, o.right - self.rect.left)
                dy = min(self.rect.bottom - o.top, o.bottom - self.rect.top)

                # Resolve the smallest overlap first
                if dx < dy:
                    if self.rect.centerx < o.centerx:
                        self.pos.x -= dx
                    else:
                        self.pos.x += dx
                else:
                    if self.rect.centery < o.centery:
                        self.pos.y -= dy
                    else:
                        self.pos.y += dy

                # Keep rect centered on updated position
                self.rect.center = self.pos

    def draw(self, surf, cam):
        r = pygame.Rect(0,0,self.size,self.size)
        r.center = (self.pos.x, self.pos.y)
        print(r, r.center)
        pygame.draw.rect(surf, self.color, cam.apply(r))
        # draw facing marker (mouse direction)
        mx, my = pygame.mouse.get_pos()
        world_mouse = Vector2(mx - self.screenW//2 + cam.pos.x, my - self.screenH//2 + cam.pos.y)
        dirv = (world_mouse - self.pos)
        if dirv.length_squared() > 0.0001:
            dirv = dirv.normalize()
            tip = self.pos + dirv * (self.size//2 + 6)
            pygame.draw.line(surf, (10,10,10), cam.apply(r).center, (tip.x - cam.pos.x + self.screenW//2, tip.y - cam.pos.y + self.screenH//2), 2)