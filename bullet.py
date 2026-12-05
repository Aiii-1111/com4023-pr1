import pygame

import config


class Bullet(pygame.sprite.Sprite):
    # keep track of all bullets
    player_bullet = pygame.sprite.GroupSingle()
    invader_bullets = pygame.sprite.Group()

    def __init__(self, x, y):
        super().__init__()
        # coordinates for initial position only
        self.x = x
        self.y = y
        self.speed = 5
        self.colour = (255, 255, 0)
        self.rect = pygame.Rect(self.x, self.y, 5, 15)

    @classmethod
    def update(cls, screen):

        # player bullets
        # update position and draw to screen
        if cls.player_bullet.sprite:
            bullet = cls.player_bullet.sprite
            bullet.rect.y -= bullet.speed
            pygame.draw.rect(screen, bullet.colour, bullet.rect)

            # kill a bullet when it leaves the screen
            if bullet.rect.y <= 0:
                bullet.kill()

        # enemy bullets
        # update and draw
        for bullet in cls.invader_bullets.sprites():
            bullet.rect.y += bullet.speed
            pygame.draw.rect(screen, bullet.colour, bullet.rect)

            # kill bullet when it leaves the screen
            if bullet.rect.y >= config.SCRN_HEIGHT:
                bullet.kill()

    @classmethod
    def detect_playerbullet_collisions(
        cls, invaders: pygame.sprite.Group, barriers: list
    ) -> None:
        hits = []
        # player bullets & invaders
        hits.extend(
            pygame.sprite.groupcollide(invaders, cls.player_bullet, False, True)
        )
        # player bullets & barriers
        for barrier in barriers:
            hits.extend(
                pygame.sprite.groupcollide(
                    barrier.sub_blocks, cls.player_bullet, False, True
                )
            )

        for obj in hits:
            obj.take_damage()

    @classmethod
    def detect_invaderbullet_collisions(
        cls, player: pygame.sprite.Sprite, barriers: list
    ) -> None:
        hits = []
        if pygame.sprite.spritecollide(player, cls.invader_bullets, True):
            player.take_damage()

        # player bullets & invaders
        # hits.extend(pygame.sprite.spritecollide(player, cls.player_bullet, True))

        # player bullets & barriers
        for barrier in barriers:
            hits.extend(
                pygame.sprite.groupcollide(
                    barrier.sub_blocks, cls.player_bullet, False, True
                )
            )

        for obj in hits:
            obj.take_damage()
