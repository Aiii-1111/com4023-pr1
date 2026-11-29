import pygame


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.x = x
        self.y = y
        self.speed = 5
        self.colour = (255, 255, 0)
        self.rect = pygame.Rect(self.x, self.y, 5, 15)

    def move(self):
        self.rect.y -= self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, self.colour, self.rect)

    def detect_collisions(self, group):
        hit_list = pygame.sprite.spritecollide(self, group, False)
        if hit_list:
            print("Hit")
        return hit_list

    # the bullet list is being stored in player.py
