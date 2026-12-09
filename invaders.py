import os
from random import randint

import numpy as np
import pygame

import config
from bullet import Bullet

ROWS = config.INV_ROWS
COLS = config.INV_COLS
screen = pygame.display.set_mode((config.SCRN_WIDTH, config.SCRN_HEIGHT))

### using the actual values for the real screen resolution and size of the invaders in the actual game
### Screen Dimension / Grid Dimension
# grid_width_ratio = 256 / 176
# grid_height_ratio = 224 / 80
pre_grid_width = config.SCRN_WIDTH * 0.65
pre_grid_height = config.SCRN_HEIGHT * 0.30

# Calculates the size for the invaders based on how many chunks the grid needs to be divided into
## assume gaps are 33% invader width
invader_w = int(pre_grid_width / (COLS + (COLS - 1) * 0.3))
invader_h = int(pre_grid_height / (ROWS + (ROWS - 1) * 0.3))
# Calculates the size for the gaps inbetween invaders
gap_x = int(invader_w * 0.3)
gap_y = int(invader_h * 0.3)
# Actual grid size based purely on invaders and gaps
grid_width = (COLS * invader_w) + ((COLS - 1) * gap_x)
grid_height = (ROWS * invader_h) + ((ROWS - 1) * gap_y)

## x/y coords point to top left of grid
grid_x = (
    config.SCRN_WIDTH - grid_width
) // 2  # middle of the grid is middle of the screen
grid_y = int(config.SCRN_HEIGHT * 0.1)  # 10% down the screen

hit_sound = pygame.mixer.Sound("assets/sounds/invader_death.mp3")


class Invader(pygame.sprite.Sprite):
    def __init__(self, x, y, image_path, points):
        super().__init__()
        self.x = x
        self.y = y
        self.dead = False
        self.image = pygame.transform.scale(
            pygame.image.load(os.path.join(image_path)), (42, 42)
        )
        self.points = points

    def set_pos(self, x, y):
        self.x = grid_x + x * (invader_w + gap_x)
        self.y = grid_y + y * (invader_h + gap_y)
        # print(self.x, self.y)

    def render(self, screen_in):
        if not self.dead:
            self.rect.center = (self.x, self.y)
            screen_in.blit(self.image, self.rect)

    def take_damage(self):
        hit_sound.play()
        config.score += self.points
        self.kill()
        self.dead = True

    def shoot(self):
        # only allow the enemies to shoot 3 bullets at a time
        if len(Bullet.invader_bullets) < 3:
            bullet_x = self.x + 8
            bullet_y = self.y - 10
            Bullet.invader_bullets.add(Bullet(bullet_x, bullet_y))


class Invader1(Invader):
    def __init__(self, x, y, image="assets/Invaders/enemy1.png", points=10):
        super().__init__(x, y, image, points)
        self.rect = self.image.get_rect()


class Invader2(Invader):
    def __init__(self, x, y, image="assets/Invaders/enemy2.png", points=20):
        super().__init__(x, y, image, points)
        self.rect = self.image.get_rect()


class Invader3(Invader):
    def __init__(self, x, y, image="assets/Invaders/enemy3.png", points=40):
        super().__init__(x, y, image, points)
        self.rect = self.image.get_rect()

class Boss(pygame.sprite.Sprite):
    def __init__(self, x=-900, y=80, image_path="assets/Invaders/invaderBoss.png", points=100):
        super().__init__()
        self.direction = 1
        self.dead = False
        self.image = pygame.transform.scale(
            pygame.image.load(os.path.join(image_path)), (42, 42)
        )
        self.rect = self.image.get_rect()
        self.points = points
        self.x = x
        self.y = y
    def render(self, screen_in):
        if not self.dead:
            self.rect.center = (self.x, self.y)
            screen_in.blit(self.image, self.rect)
            # pygame.draw.circle(screen_in, (255,255,255), (self.x, self.y), 20)

    def take_damage(self):
        config.score += self.points
        self.kill()
        self.dead = True

    def shoot(self):
        # only allow the enemies to shoot 3 bullets at a time
        if len(Bullet.invader_bullets) < 3:
            bullet_x = self.x + 8
            bullet_y = self.y - 10
            Bullet.invader_bullets.add(Bullet(bullet_x, bullet_y))
    def move(self):
        self.x += self.direction * 3
        if self.x >= 2000 or self.x <= -1000:
            self.direction = self.direction * -1

        # print("Current boss pos:", self.x, self.y)







class Grid:
    def __init__(self):
        self.direction = 1
        self.speed = 1
        self.stepx = 0.1
        self.stepy = (
            0.6  ## I am moving this down one just because the grid starts too high
        )

        self.tick = 0
        self.moveCount = 0
        self.grid = np.empty((ROWS, COLS), dtype=object)
        self.group = pygame.sprite.Group()
        self.max_bullets = 0
        self.boss = Boss()

        self.new_wave()

    def move(self):
        if (len(self.group) < 30) and (self.speed != 1.5):
            if (len(self.group) < 15) and (self.speed != 2):
                self.speed = (self.speed / 1.5) * 2
            else:
                self.speed = self.speed * 1.5

        if (self.moveCount == 6) or (
            (self.moveCount - 6) % 12 == 0
        ):  ## Only when the invader reaches the edge will the group go down
            self.stepy += 1
            self.stepx -= (
                0.5 * self.direction
            )  # This is needed to stop the invader from moving across the x axis when going down...
            self.direction = (
                -1 * self.direction
            )  ## This changes the direction when going down
        for r in range(ROWS):
            for c in range(COLS):
                self.grid[r, c].set_pos(c + self.stepx, r + self.stepy)
                # print(c + self.stepx)
                # print(r + self.stepy)
        self.moveCount += 1

    def new_wave(self):
        self.group.empty()
        self.moveCount = 0
        self.max_bullets += 1
        self.direction = 1
        self.grid = np.empty((ROWS, COLS), dtype=object)
        self.stepx = 0.1
        self.stepy = 0.6
        self.group.add(self.boss)



        # place invaders inside grid
        for r in range(1):
            for c in range(COLS):
                self.grid[r, c] = Invader3(c + self.stepx, r + self.stepy)
                self.group.add(self.grid[r, c])
        for r in range(1, 3):
            for c in range(COLS):
                self.grid[r, c] = Invader2(c + self.stepx, r + self.stepy)
                self.group.add(self.grid[r, c])
        for r in range(3, 5):
            for c in range(COLS):
                self.grid[r, c] = Invader1(c + self.stepx, r + self.stepy)
                self.group.add(self.grid[r, c])

    def trigger_move(self, tick=0):
        if len(self.group) < 1:
            self.new_wave()
        else:
            self.tick = tick
            if self.tick % (65 // self.speed) == 0:
                self.stepx += 0.5 * self.direction
                self.move()
            self.boss.move()




    def trigger_shoot(self, tick=0):
        self.tick = tick
        if not (self.tick % 90):
            randomInteger = randint(0, len(self.group) - 1)
            randInvader = list(self.group)[randomInteger]
            randInvader.shoot()

    def render_all(self, screen_in):
        for a in self.grid:
            for b in a:
                b.render(screen_in)
        self.boss.render(screen_in)
    def run(self, screen, tickCount):
        self.trigger_move(tickCount)
        self.trigger_shoot(tickCount)
        self.render_all(screen)
        # if tickCount == 1600:
        #     self.group.empty()
        # keys = pygame.key.get_pressed()
        # if keys[pygame.K_r]:
            # self.group.empty()
