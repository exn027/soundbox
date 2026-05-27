import pygame
import time
from config import *
from ui.player import draw_bootscreen

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Soundbox")
    clock = pygame.time.Clock()

    fonts = {
        'big': pygame.font.SysFont("monospace", 36, bold=True),
        'small': pygame.font.SysFont("monospace", 16, bold=True),
        'tiny': pygame.font.SysFont("monospace", 11)
    }

    # Bootscreen
    boot_start = time.time()
    while time.time() - boot_start < 3:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        draw_bootscreen(screen, fonts['big'], fonts['small'])
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()