import pygame
from config import *

def draw_filemanager(screen, fonts, entries, current_index):
    from config import ACCENT, DARK, GRAY, WHITE, BLACK
    screen.fill(DARK)
    title = fonts['small'].render("Dateien", True, ACCENT)
    screen.blit(title, (10, 5))

    if not entries:
        msg = fonts['small'].render("Keine Dateien gefunden", True, GRAY)
        r = msg.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(msg, r)
        return
    
    max_visible = 9
    start =max(0, current_index - max_visible // 2)
    end = min(len(entries), start + max_visible)

    # Einfache Liste der Dateien
    for i, entry in enumerate(entries[start:end]):
        real_index = start + i
        is_dir = 'directory' in entry
        name = entry.get('directory', entry.get('file', '?')).split('/')[-1]
        icon = ">" if is_dir else " "
        text = icon + name
        color = WHITE if real_index == current_index else ACCENT
        surf = fonts['small'].render(text, True, color)
        screen.blit(surf, (10, 30 + i * 22))

    hint = fonts['tiny'].render("PREV/NEXT: Navigation PLAY: Öffnen M: Zurück", True, GRAY)
    screen.blit(hint, (5, 225))