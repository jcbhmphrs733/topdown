# topdown.py — Minimal top-down game using pygame
# Requirements: pygame (pip install pygame)
import pygame, sys, math, random
from pygame.math import Vector2
from Camera import Camera
from Player import Player
from Bullet import Bullet
from Enemy import Enemy


pygame.init()
screenW, screenH = 960, 640
screen = pygame.display.set_mode((screenW, screenH))
clock = pygame.time.Clock()
FONT = pygame.font.Font(None, 24)
FPS = 60

# --- Settings
BULLET_SPEED = 800
FIRE_COOLDOWN = 0.125    # seconds

# --- Utility
def clamp(v, a, b): return max(a, min(b, v))


# --- World setup
player = Player((0,0), screenW, screenH)
camera = Camera(screenW, screenH)

# create some random obstacles (rects in world coords)
obstacles = []
for i in range(30):
    w = random.randint(60, 180)
    h = random.randint(40, 140)
    x = random.randint(-1600, 1600)
    y = random.randint(-1200, 1200)
    obstacles.append(pygame.Rect(x, y, w, h))

# ensure a few open spaces by removing overlaps near origin
obstacles = [o for o in obstacles if not o.collidepoint(0,0)]

# spawn enemies
enemies = [Enemy((random.randint(-800,800), random.randint(-600,600))) for _ in range(6)]
bullets = []

# --- Main loop
def main():
    running = True
    last_time = pygame.time.get_ticks() / 1000.0
    while running:
        t = pygame.time.get_ticks() / 1000.0
        dt = t - last_time
        last_time = t
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        keys = pygame.key.get_pressed()
        # shooting
        if pygame.mouse.get_pressed()[0]:
            if t - player.last_shot >= FIRE_COOLDOWN:
                mx, my = pygame.mouse.get_pos()
                world_mouse = Vector2(mx - screenW//2 + camera.pos.x, my - screenH//2 + camera.pos.y)
                dirv = (world_mouse - player.pos)
                if dirv.length_squared() == 0:
                    dirv = Vector2(1,0)
                vel = dirv.normalize() * BULLET_SPEED
                b = Bullet(player.pos + dirv.normalize()*(player.size//2 + 6), vel)
                bullets.append(b)
                player.last_shot = t
        # update
        player.update(dt, keys, obstacles)
        camera.update(player.pos)
        for e in enemies:
            e.update(dt, player, obstacles)
        for b in bullets:
            b.update(dt, obstacles)
        # bullet-enemy collisions
        for b in bullets:
            if not b.alive: continue
            for e in enemies:
                if e.rect.colliderect(b.rect):
                    e.health -= 20
                    b.alive = False
                    break
        # enemy-player collisions
        for e in enemies:
            if e.rect.colliderect(player.rect):
                player.health -= 20 * dt  # damage over time while touching
                player.health = clamp(player.health, 0, 100)
        # cleanup dead
        bullets[:] = [b for b in bullets if b.alive]
        enemies[:] = [e for e in enemies if e.health > 0]
        # spawn occasional enemies
        if random.random() < 0.01:
            enemies.append(Enemy((random.randint(-900,900), random.randint(-700,700))))
        # camera
        camera.update(player.pos)
        # draw
        screen.fill((40,40,45))
        # draw a simple grid for orientation (world coords)
        grid_size = 128
        start_x = int(((-camera.pos.x - 5000) // grid_size) * grid_size)
        end_x = int(((-camera.pos.x + 5000) // grid_size) * grid_size)
        start_y = int(((-camera.pos.y - 5000) // grid_size) * grid_size)
        end_y = int(((-camera.pos.y + 5000) // grid_size) * grid_size)
        for gx in range(start_x, end_x + grid_size, grid_size):
            x = gx - camera.pos.x + screenW//2
            pygame.draw.line(screen, (30,30,35), (x, 0), (x, screenH))
        for gy in range(start_y, end_y + grid_size, grid_size):
            y = gy - camera.pos.y + screenH//2
            pygame.draw.line(screen, (30,30,35), (0, y), (screenW, y))
        # world objects
        for o in obstacles:
            pygame.draw.rect(screen, (100,100,110), camera.apply(o))
        for e in enemies:
            e.draw(screen, camera)
        for b in bullets:
            b.draw(screen, camera)
        player.draw(screen, camera)
        # HUD
        hp_text = FONT.render(f"HP: {int(player.health)}", True, (220,220,220))
        info = FONT.render(f"Enemies: {len(enemies)}  Bullets: {len(bullets)}", True, (180,180,180))
        screen.blit(hp_text, (10, 10))
        screen.blit(info, (10, 34))
        if player.health <= 0:
            over = FONT.render("YOU DIED — press R to restart or ESC to quit", True, (240,80,80))
            screen.blit(over, (screenW//2 - over.get_width()//2, 40))
            if keys[pygame.K_r]:
                reset_world()
        # controls info
        ctrl = FONT.render("WASD / Arrows to move — Left click to shoot — ESC to quit", True, (120,120,120))
        screen.blit(ctrl, (10, screenH - 28))
        pygame.display.flip()
        # input: quit
        if keys[pygame.K_ESCAPE]:
            running = False
        clock.tick(FPS)

def reset_world():
    global player, enemies, bullets
    player = Player((0,0), screenW, screenH)
    enemies = [Enemy((random.randint(-800,800), random.randint(-600,600))) for _ in range(6)]
    bullets = []

if __name__ == "__main__":
    main()
    pygame.quit()
    sys.exit()
