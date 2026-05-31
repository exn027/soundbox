# Display
SCREEN_WIDTH = 320
SCREEN_HEIGHT = 240
FPS = 30

# Farben
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (50, 50, 50)
ACCENT = (135, 206, 235)
DARK = (15, 15, 15)

# Button Mapping (Laptop)
BUTTON_PLAY = "space"
BUTTON_NEXT = "right"
BUTTON_PREV = "left"
BUTTON_MENU = "m"
BUTTON_RETURN = "backspace"
BUTTON_POWER = "p"

# GPIO Pins (Pi Zero 2W)
GPIO_PLAY = 17
GPIO_NEXT = 18
GPIO_PREV = 27
GPIO_MENU = 22
GPIO_RETURN = 23
GPIO_POWER = 24

# MPD 
MPD_HOST = "localhost"
MPD_PORT = 6600

# Pfade
MUSIC_DIR = "/home/eren/Music"

# Themes
THEMES = {
    'Standard': {
        'ACCENT': (135, 206, 235),
        'DARK': (15, 15, 15),
        'GRAY': (50, 50, 50),
    },
    'Karmesin': {
        'ACCENT': (180, 30, 45),
        'DARK': (10, 5, 5),
        'GRAY': (60, 30, 30),
    },
    'Lila': {
        'ACCENT': (100, 50, 160),
        'DARK': (8, 5, 15),
        'GRAY': (45, 35, 60),
    },
}

CURRENT_THEME = 'Standard'