import pygame

import config


class Powerup(pygame.sprite.Sprite):
    def __init__(self, color, x):
        super().__init__()
        self.rect = pygame.Rect(x, 50, 5, 15)
        self.color = color
        self.speed = 2
        self.expiry = 500

    def draw_powerup(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)

    def on_collide(self):
        self.kill()

    def update_position(self):
        if self.rect.y > config.SCRN_HEIGHT:
            self.kill()
        else:
            self.rect.y += self.speed


class HealthUp(Powerup):
    def __init__(self, x, color="#00FFFF"):
        super().__init__(x=x, color=color)

    def on_collide(self, player, *args):
        player.health += 1
        super().on_collide()
