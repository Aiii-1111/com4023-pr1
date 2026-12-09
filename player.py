import pygame

import bullet
import config

hit_sound = pygame.mixer.Sound("assets/sounds/oof.mp3")


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        # coordinates for initial position
        self.x = config.SCRN_WIDTH / 2
        self.y = config.SCRN_HEIGHT - 50
        self.speed = 2.5
        self.health = 3
        self.rect = pygame.Rect(self.x, self.y, 50, 30)

    def move(self):
        # move based on player input
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.x > 0:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] and self.x < config.SCRN_WIDTH - 50:
            self.x += self.speed

    def shoot(self):
        # only allow the player to shoot one bullet at a time
        if not bullet.Bullet.player_bullet:
            bullet_x = self.x + 22
            bullet_y = self.y - 20
            bullet.Bullet.player_bullet.add(bullet.Bullet(bullet_x, bullet_y))

    def update(self, screen):
        # update position from player input
        self.move()
        self.rect.topleft = (self.x, self.y)

        # draw player
        pygame.draw.rect(screen, config.SPRITE_COLOUR, (self.x, self.y, 50, 30))
        pygame.draw.rect(
            screen, config.SPRITE_COLOUR, (self.x + 15, self.y - 10, 20, 10)
        )
        pygame.draw.rect(
            screen, config.SPRITE_COLOUR, (self.x + 23, self.y - 20, 4, 10)
        )
        # allows player to take damage when hit by bullet

    def take_damage(self):
        hit_sound.play()
        self.health -= 1
