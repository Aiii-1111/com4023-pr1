import pygame

import config
from bullet import Bullet


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        # coordinates for initial position
        self.x = config.SCRN_WIDTH / 2
        self.y = config.SCRN_HEIGHT - 50
        self.speed = 2.5
        self.health = 3
        self.bullets = pygame.sprite.GroupSingle()

    def move(self):
        # move based on player input
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.x > 0:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] and self.x < 750:
            self.x += self.speed

    def shoot(self):
        # only allow the player to shoot one bullet at a time
        if not self.bullets:
            bullet_x = self.x + 22
            bullet_y = self.y - 20
            self.bullets.add(Bullet(bullet_x, bullet_y))

    def update(self, screen):
        # update position from player input
        self.move()

        # draw player
        pygame.draw.rect(screen, config.SPRITE_COLOUR, (self.x, self.y, 50, 30))
        pygame.draw.rect(
            screen, config.SPRITE_COLOUR, (self.x + 15, self.y - 10, 20, 10)
        )
        pygame.draw.rect(
            screen, config.SPRITE_COLOUR, (self.x + 23, self.y - 20, 4, 10)
        )

        # draw bullets & update position
        if self.bullets:
            self.bullets.update(screen)
