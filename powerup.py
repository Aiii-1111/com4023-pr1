import random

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


class PowerupManager:
    all_active_powerups = pygame.sprite.Group()
    powerup_expiry_timers = pygame.sprite.Group()
    powerup_ids = (1, 2)

    @classmethod
    def spawn_powerup(cls, ticks):
        if ticks % 1200 == 0:
            # select a powerup to spawn
            new_id = random.randint(cls.powerup_ids[0], cls.powerup_ids[-1])
            # generate x spawn pos
            x = random.randint(50, config.SCRN_WIDTH - 50)
            # spawn powerup based on id
            match new_id:
                case 1:
                    cls.all_active_powerups.add(HealthUp(x))
                case 2:
                    cls.all_active_powerups.add(SpeedUp(x))

    @classmethod
    def detect_collisions(cls, player):
        hits = []
        hits.extend(pygame.sprite.spritecollide(player, cls.all_active_powerups, True))

        for obj in hits:
            obj.on_collide(player, cls.powerup_expiry_timers)

    @classmethod
    def check_powerup_expiry(cls, player):
        for timer in cls.powerup_expiry_timers:
            timer.expiry -= 1
            if timer.expiry <= 1:
                timer.on_expiry(player)

    @classmethod
    def update_all(cls, surface):
        # update and draw powerups
        for powerup in cls.all_active_powerups:
            powerup.update_position()
            powerup.draw_powerup(surface)


class SpeedUp(Powerup):
    def __init__(self, x, color="#ff0000"):
        super().__init__(x=x, color=color)

    def on_collide(self, player, expiry_group):
        player.speed = 5
        # remove from active powerups
        super().on_collide()
        # add to expiry check group
        expiry_group.add(self)

    def on_expiry(self, player):
        self.kill()
        player.speed = 3


class HealthUp(Powerup):
    def __init__(self, x, color="#00FFFF"):
        super().__init__(x=x, color=color)

    def on_collide(self, player, *args):
        player.health += 1
        super().on_collide()
