import pygame
import time
from config import *
from ui.player import draw_bootscreen
from ui.player import draw_player
from ui.filebrowser import draw_filemanager
from ui.settings import draw_settings, handle_settings_input, DEFAULT_SETTINGS

def apply_theme(theme_name):
        from config import THEMES, ACCENT, DARK, GRAY
        import config
        theme = THEMES.get(theme_name, THEMES['Standard'])
        config.ACCENT = theme['ACCENT']
        config.DARK = theme['DARK']
        config.GRAY = theme['GRAY']

def main():
    pygame.init()
    pygame.key.set_repeat(350,100)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Soundbox")
    clock = pygame.time.Clock()

    fonts = {
        'big': pygame.font.SysFont("monospace", 36, bold=True),
        'small': pygame.font.SysFont("monospace", 16, bold=True),
        'tiny': pygame.font.SysFont("monospace", 11),
        'icons': pygame.font.SysFont("symbola", 12)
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
    menu_options = ["Dateien", "Settings"]
    menu_index = 0
    status = {}
    current_song = {}
    file_entries = []
    file_index = 0
    settings_state = dict(DEFAULT_SETTINGS)
    settings_index = 0
    editing_volume = False
    file_history = []

    if mpd.connected:
        raw = mpd.list_directory("")
        dirs = sorted([e for e in raw if 'directory' in e], key=lambda x: x['directory'].lower())
        files = sorted([e for e in raw if 'file' in e], key=lambda x: x['file'].lower())
        file_entries = dirs + files
        print(f"file_entries: {file_entries}")

    running = True
    while running:
        # MPD Status
        if mpd.connected:
            status = mpd.get_status()
            current_song = mpd.get_current_song()

        # Event Handler
            for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_p:
                            running = False

                        elif event.key == pygame.K_m:
                            if current_screen == "filemanager":
                                if file_history:
                                    prev_entries, prev_index = file_history.pop()
                                    file_entries[:] = prev_entries
                                    file_index = prev_index
                                else:
                                    current_screen = "menu"
                            elif current_screen == "main":
                                current_screen = "menu"
                                menu_index = 0
                            else:
                                current_screen = "main"

                        elif current_screen == "menu":
                            if event.key == pygame.K_RIGHT:
                                menu_index = (menu_index + 1) % len(menu_options)
                            elif event.key == pygame.K_LEFT:
                                menu_index = (menu_index - 1) % len(menu_options)
                            elif event.key == pygame.K_SPACE:
                                if menu_options[menu_index] == "Settings":
                                    current_screen = "settings"
                                elif menu_options[menu_index] == "Dateien":
                                    current_screen = "filemanager"

                        elif current_screen == "filemanager":
                            if event.key == pygame.K_RIGHT:
                                file_index = (file_index + 1) % max(len(file_entries), 1)
                            elif event.key == pygame.K_LEFT:
                                file_index = (file_index - 1) % max(len(file_entries), 1)
                            elif event.key == pygame.K_SPACE:
                                if file_entries:
                                    entry = file_entries[file_index]
                                if 'directory' in entry:
                                    raw = mpd.list_directory(entry['directory'])
                                    dirs = sorted([e for e in raw if 'directory' in e], key=lambda x: x['directory'].lower())
                                    files = sorted([e for e in raw if 'file' in e], key=lambda x: x['file'].lower())
                                    file_history.append((list(file_entries), file_index))
                                    file_entries[:] = dirs + files
                                    file_index = 0
                                elif 'file' in entry:
                                    mpd.clear_queue()
                                    mpd.add_file(entry['file'])
                                    mpd.play_pos(0)
                                    current_screen = "main"   

                        elif current_screen == "settings":
                            settings_index, settings_state, go_back, editing_volume = handle_settings_input(
                                event, settings_state, settings_index, editing_volume, mpd)
                            if go_back:
                                current_screen = "main"

                        elif current_screen == "main":
                            if event.key == pygame.K_SPACE:
                                if mpd.connected:
                                    state = status.get('state', 'stop')
                                    if state == 'stop':
                                        mpd.shuffle_play()
                                    else:
                                        mpd.toggle_play_pause()
                            elif event.key == pygame.K_RIGHT:
                                mpd.next_track()
                            elif event.key == pygame.K_LEFT:
                                mpd.prev_track()
        # Rendern
        if current_screen == "main":
            draw_player(screen, fonts, status, current_song)

        elif current_screen == "menu":
            from config import ACCENT, DARK, GRAY, WHITE, BLACK
            screen.fill(DARK)
            title = fonts['big'].render("Menu", True, ACCENT)
            screen.blit(title, (40, 30))
            for i, option in enumerate(menu_options):
                color = WHITE if i == menu_index else GRAY
                opt = fonts['small'].render(option, True, color)
                screen.blit(opt, (60 + i * 120, 100))

        elif current_screen == "filemanager":
            draw_filemanager(screen, fonts, file_entries, file_index)

        elif current_screen == "settings":
            draw_settings(screen, fonts, settings_state, settings_index, editing_volume)

        apply_theme(settings_state.get('theme', 'Standard'))
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()    
                

if __name__ == "__main__":
    main()