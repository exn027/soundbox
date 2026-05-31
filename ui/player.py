import pygame
from config import *

def draw_bootscreen(screen, font_big, font_small):
    from config import ACCENT, DARK, GRAY, WHITE, BLACK
    screen.fill(DARK)
    title = font_big.render("Soundbox", True, ACCENT)
    title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20))
    screen.blit(title, title_rect)
    subtitle = font_small.render("By Eren", True, WHITE)
    subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
    screen.blit(subtitle, subtitle_rect)

def draw_player(screen, fonts, status, current_song):
    from config import ACCENT, DARK, GRAY, WHITE, BLACK
    screen.fill(DARK)
   
    # Uhrzeit + Status oben
    time_str = __import__('time').strftime("%H:%M")
    vol = status.get('volume', 0)
    state = status.get('state', 'stop')
    state_icon = "▶" if state == 'play' else ("⏸" if state == 'pause' else "■")
    top_str = f"{time_str}   {state_icon}   Vol: {vol}%"
    top_surf = fonts['icons'].render(top_str, True, ACCENT)
    screen.blit(top_surf, (10, 8))

    # Songname + Artist
    if current_song:
        title = current_song.get('title', '?')
        artist = current_song.get('artist', '')
        title_surf = fonts['small'].render(title, True, WHITE)
        artist_surf = fonts['tiny'].render(artist, True, GRAY)
        title_rect = title_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20))
        artist_rect = artist_surf.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 5))
        screen.blit(title_surf, title_rect)
        screen.blit(artist_surf, artist_rect)
    else:
        hint = fonts['small'].render("Kein Song", True, GRAY)
        r = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(hint, r)

    # Fortschrittsbalken
    elapsed = status.get('elapsed', 0)
    duration = status.get('duration', 1) or 1
    bar_x, bar_y = 20, SCREEN_HEIGHT - 40
    bar_w, bar_h = SCREEN_WIDTH - 40, 4
    pygame.draw.rect(screen, GRAY, (bar_x, bar_y, bar_w, bar_h), border_radius=2)
    filled = int(bar_w * min(elapsed / duration, 1.0))
    pygame.draw.rect(screen, ACCENT, (bar_x, bar_y, filled, bar_h), border_radius=2)

    # Zeit
    def fmt(s):
        s = int(s)
        return f"{s // 60}:{s % 60:02d}"
    screen.blit(fonts['tiny'].render(fmt(elapsed), True, GRAY), (bar_x, bar_y + 8))
    t = fonts['tiny'].render(fmt(duration), True, GRAY)
    screen.blit(t, (bar_x + bar_w - t.get_width(), bar_y + 8))