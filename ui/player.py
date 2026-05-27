import pygame
from config import *

def draw_bootscreen(screen, font_big, font_small):
    screen.fill(DARK)
    title = font_big.render("Soundbox", True, ACCENT)
    title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20))
    screen.blit(title, title_rect)
    subtitle = font_small.render("By Eren", True, WHITE)
    subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
    screen.blit(subtitle, subtitle_rect)