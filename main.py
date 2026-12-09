# Imports --------------------------------------------------------------------------
import pygame

pygame.init()
pygame.mixer.init()

import bullet
import config
import invaders
import powerup
from barriers import Barrier
from player import Player

# Setup ------------------------------------------------------------------------------
# 4:3 aspect ratio in 1080p
SCRN_HEIGHT = config.SCRN_HEIGHT
SCRN_WIDTH = config.SCRN_WIDTH
# for placing score and life text
TEXT_HORIZ_PADDING = 100
TEXT_VERT_PADDING = 50
# colours
BG_COLOUR = "#191919"
TEXT_COLOUR = "#F1E9DA"
SPRITE_COLOUR = config.SPRITE_COLOUR

# initialise screen
pygame.display.set_caption("Space Invaders")
clock = pygame.time.Clock()
screen = pygame.display.set_mode((SCRN_WIDTH, SCRN_HEIGHT))
screen.fill(BG_COLOUR)

# set up bg music
pygame.mixer.music.load("assets/sounds/Mass Destruction.mp3")
pygame.mixer.music.set_volume(0.45)
pygame.mixer.music.play(loops=-1, fade_ms=8000)

# setting up text to show score & lives
game_font_large = pygame.font.Font("assets/Silkscreen-Regular.ttf", 70)
game_font_regular = pygame.font.Font("assets/Silkscreen-Regular.ttf", 30)


def update_game_text(player, score):

    lives_text = game_font_regular.render(
        f"Lives: {player.health}", True, TEXT_COLOUR, BG_COLOUR
    )
    livestext_rect = lives_text.get_rect()
    livestext_rect.center = (SCRN_WIDTH - TEXT_HORIZ_PADDING, TEXT_VERT_PADDING)

    score_text = game_font_regular.render(
        f"Score: {score}", True, TEXT_COLOUR, BG_COLOUR
    )
    scoretext_rect = score_text.get_rect()
    scoretext_rect.center = (TEXT_HORIZ_PADDING, TEXT_VERT_PADDING)

    return lives_text, livestext_rect, score_text, scoretext_rect


# Game methods ------------------------------------------------------------------------------
def game_loop():

    # game setup ----------------------------------
    player = Player()
    config.score = 0

    powerups = powerup.PowerupManager()
    tickCount = 0

    # initialise invaders grid
    grid = invaders.Grid()

    # setting up barriers
    barrier_x = SCRN_WIDTH / 8
    barrier_y = SCRN_HEIGHT - 200
    barrier_list = []
    for i in range(4):
        barrier_list.append(Barrier(x=barrier_x, y=barrier_y))
        barrier_list[i].new_barrier_cluster()
        barrier_x += SCRN_WIDTH / 5

    # Gameloop ----------------------------------
    while player.health > 0:
        # handle quitting
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            # allow player to shoot
            if event.type == pygame.KEYDOWN:  # noqa: SIM102
                if event.key == pygame.K_SPACE:
                    player.shoot()

        tickCount += 1

        # fill screen and add text
        screen.fill(BG_COLOUR)
        lives_text, livestext_rect, score_text, scoretext_rect = update_game_text(
            player, config.score
        )

        # update all objects
        bullet.Bullet.update(screen)

        grid.run(screen, tickCount)


        player.update(screen)  # also draws the player
        powerups.spawn_powerup(tickCount)
        powerups.check_powerup_expiry(player)

        # detect collisions
        bullet.Bullet.detect_playerbullet_collisions(grid.group, barrier_list)
        bullet.Bullet.detect_invaderbullet_collisions(player, barrier_list)
        powerups.detect_collisions(player)

        # draw all objects
        grid.render_all(screen)
        powerups.update_all(screen)
        for b in barrier_list:
            b.draw_barrier(surface=screen)

        screen.blit(lives_text, livestext_rect)
        screen.blit(score_text, scoretext_rect)

        # render screen contents
        pygame.display.update()
        clock.tick(60)
        if grid.stepy > 8:
            grid.new_wave()
            player.take_damage()
    game_over_scrn()


# create text saying "GAME OVER" & allow retry
def game_over_scrn():
    gameover_text = game_font_large.render("GAME OVER\n", True, TEXT_COLOUR, BG_COLOUR)
    gameover_rect = gameover_text.get_rect()
    gameover_rect.center = (int(SCRN_WIDTH / 2), int(SCRN_HEIGHT / 2))

    restart_text = game_font_regular.render(
        f"\nyour score was: {config.score}\npress enter key to exit\npress any other key to retry",
        True,
        TEXT_COLOUR,
        BG_COLOUR,
    )
    restartext_rect = restart_text.get_rect()
    restartext_rect.center = (int(SCRN_WIDTH / 2), int(SCRN_HEIGHT / 2) + 100)

    gameover = True

    while gameover:
        screen.fill(BG_COLOUR)
        screen.blit(gameover_text, gameover_rect)
        screen.blit(restart_text, restartext_rect)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                gameover = False
                if event.key == pygame.K_RETURN:
                    home_scrn()
                else:
                    game_loop()


# home screen from when the game first runs
def home_scrn():
    title_text = game_font_large.render(
        "SPACE INVADERS\n", True, TEXT_COLOUR, BG_COLOUR
    )
    titletext_rect = title_text.get_rect()
    titletext_rect.center = (int(SCRN_WIDTH / 2), int(SCRN_HEIGHT / 2))

    start_text = game_font_regular.render(
        "\npress any key to begin", True, TEXT_COLOUR, BG_COLOUR
    )
    starttext_rect = start_text.get_rect()
    starttext_rect.center = (int(SCRN_WIDTH / 2), int(SCRN_HEIGHT / 2) + 100)

    home_scrn = True

    while home_scrn:
        screen.fill(BG_COLOUR)
        screen.blit(title_text, titletext_rect)
        screen.blit(start_text, starttext_rect)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                home_scrn = False

    game_loop()


if __name__ == "__main__":
    home_scrn()
