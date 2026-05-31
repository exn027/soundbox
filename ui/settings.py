import pygame
from config import *

SETTINGS_OPTIONS = ['volume', 'shuffle', 'repeat', 'single', 'theme']

DEFAULT_SETTINGS = {
    'volume': 80,
    'shuffle': False,
    'repeat': False,
    'single': False,
}

def draw_settings(screen, fonts, settings_state, settings_index, editing_volume=False):
    from config import ACCENT, DARK, GRAY, WHITE, BLACK
    screen.fill(DARK)

    title = fonts['big'].render("Settings", True, ACCENT)
    screen.blit(title, (40, 10))

    options = [
    ("Lautstarke", None),
    ("Shuffle", settings_state.get('shuffle', False)),
    ("Repeat", settings_state.get('repeat', False)),
    ("Single", settings_state.get('single', False)),
    ("Theme", settings_state.get('theme', 'Standard')),
    ]

    for i, (label, val) in enumerate(options):
        y = 60 + i * 35
        is_selected = i == settings_index
        color = (255,255, 100) if is_selected else ACCENT

            #Highlight Hintergund wenn ausgewählt
        if is_selected:
            pygame.draw.rect(screen, (40, 80, 110), (10, y-2, SCREEN_WIDTH-20, 24), border_radius=4)

        if i == 0:
            vol = settings_state.get('volume', 80)
            screen.blit(fonts['small'].render("Lautstarke", True, color), (20, y))
            bar_x, bar_y = 20, y + 18
            bar_w, bar_h = 200, 8
            filled = int(bar_w * vol / 100)
            pygame.draw.rect(screen, GRAY, (bar_x, bar_y, bar_w, bar_h), border_radius=4)
            bar_color = WHITE if editing_volume else ACCENT
            pygame.draw.rect(screen, bar_color, (bar_x, bar_y, filled, bar_h), border_radius=4)
            screen.blit(fonts['tiny'].render(f"{vol}%", True, WHITE), (bar_x + bar_w + 8, bar_y))

        elif i == 4:
            theme_val = settings_state.get('theme', 'Standard')
            screen.blit(fonts['small'].render(f"Theme: {theme_val}", True, color), (20, y))

        else:
            val_str = "AN" if val else "AUS"
            screen.blit(fonts['small'].render(f"{label}: {val_str}", True, color), (20, y))

    if editing_volume:
        hint = "PREV/NEXT: Lautstarke PLAY: Fertig"
    else:
        hint = "PREV/NEXT: Navigation PLAY: Auswahl M: Zuruck"
    screen.blit(fonts['tiny'].render(hint, True, GRAY), (5, 225))


def handle_settings_input(event, settings_state, settings_index, editing_volume=False, mpd=None):
    go_back = False

    if editing_volume:
        if event.key == pygame.K_RIGHT:
            settings_state['volume'] = min(100, settings_state['volume'] + 5)
            if mpd and mpd.connected:
                mpd.set_volume(settings_state['volume'])
        elif event.key == pygame.K_LEFT:
            settings_state['volume'] = max(0, settings_state['volume'] - 5)
            if mpd and mpd.connected:
                mpd.set_volume(settings_state['volume'])
        elif event.key == pygame.K_SPACE:
            editing_volume = False
    else:
        if event.key == pygame.K_RIGHT:
            settings_index = (settings_index + 1) % len(SETTINGS_OPTIONS)
        elif event.key == pygame.K_LEFT:
            settings_index = (settings_index - 1) % len(SETTINGS_OPTIONS)
        elif event.key == pygame.K_SPACE:
            option = SETTINGS_OPTIONS[settings_index]
            if option == 'volume':
                editing_volume = True
            elif option == 'shuffle':
                settings_state['shuffle'] = not settings_state['shuffle']
                if mpd and mpd.connected:
                    mpd.set_random(settings_state['shuffle'])
            elif option == 'repeat':
                settings_state['repeat'] = not settings_state['repeat']
                if mpd and mpd.connected:
                    mpd.set_repeat(settings_state['repeat'])
            elif option == 'single':
                settings_state['single'] = not settings_state['single']
                if mpd and mpd.connected:
                    mpd.set_single(settings_state['single'])
            elif option == 'theme':
                from config import THEMES
                theme_list = list(THEMES.keys())
                current = settings_state.get('theme', 'Standard')
                current_idx = theme_list.index(current) if current in theme_list else 0
                next_idx = (current_idx + 1) % len(theme_list)
                settings_state['theme'] = theme_list[next_idx]

    return settings_index, settings_state, go_back, editing_volume
