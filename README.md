# Soundbox

Soundbox ist ein kompakter Musikplayer mit **Pygame-UI** und **MPD-Anbindung** (Music Player Daemon), optimiert für kleine Displays wie beim Raspberry Pi.

## Funktionen

- Bootscreen und schlanke Player-Oberfläche
- Steuerung von Play/Pause, Next/Previous und Shuffle-Wiedergabe
- Dateibrowser für MPD-Verzeichnisse und direkte Titelauswahl
- Einstellungsmenü für Lautstärke, Shuffle, Repeat und Single
- MPD-Reconnect-Logik bei Verbindungsproblemen

## Voraussetzungen

- Python 3.10+ (empfohlen)
- Laufender MPD-Server
- Zugriff auf eine MPD-Musikbibliothek

Python-Abhängigkeiten:

- `pygame`
- `python-mpd2`

## Installation

```bash
cd /tmp/workspace/exn027/soundbox
python -m venv .venv
source .venv/bin/activate
pip install pygame python-mpd2
```

## Konfiguration

Relevante Einstellungen befinden sich in:

- `/tmp/workspace/exn027/soundbox/config.py`

Wichtige Parameter:

- Display: `SCREEN_WIDTH`, `SCREEN_HEIGHT`, `FPS`
- MPD: `MPD_HOST`, `MPD_PORT`
- Musikpfad: `MUSIC_DIR`
- Tasten- und GPIO-Mapping

## Starten

```bash
cd /tmp/workspace/exn027/soundbox
python /tmp/workspace/exn027/soundbox/main.py
```

## Bedienung (Standard-Tasten)

- `Space`: Play/Pause bzw. Auswahl/Öffnen in Menüs
- `Right`: Nächster Track / Navigation rechts
- `Left`: Vorheriger Track / Navigation links
- `M`: Menü öffnen / zurück
- `P`: Anwendung beenden

## Projektstruktur

```text
soundbox/
├── main.py            # App-Loop und Screen-Navigation
├── config.py          # Display-, Input- und MPD-Konfiguration
├── mpd_client.py      # MPD-Wrapper und Steuerfunktionen
└── ui/
    ├── player.py      # Haupt-Playeransicht und Bootscreen
    ├── filebrowser.py # Dateiansicht und Auswahl
    └── settings.py    # Einstellungsmenü und Input-Handling
```

## Hinweise

- Es gibt aktuell keine automatisierten Tests im Repository.
- Für den Betrieb muss MPD erreichbar sein, andernfalls sind Player-Funktionen eingeschränkt.
