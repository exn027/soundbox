import pygame
import time
from config import *
from ui.player import draw_bootscreen
from ui.player import draw_player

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

    # MPD verbinden
    from mpd_client import MpdController
    mpd = MpdController()
    mpd.connect() 

    # App State
    current_screen = "main"
    status = {}
    current_song = {}

    running = True
    while running:
        # MPD Status
        if mpd.connected:
            status = mpd.get_status()
            current_song = mpd.get_current_song()

        # Events
            for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_p:
                            running = False

        # Rendern
        if current_screen == "main":
            draw_player(screen, fonts, status, current_song)
            
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()    
                

if __name__ == "__main__":
    main()