from mpd import MPDClient, ConnectionError, CommandError
from config import MPD_HOST, MPD_PORT

class MpdController:
    def __init__(self):
        self.client = MPDClient()
        self.connected = False

    def connect(self):
        try:
            self.client.connect(MPD_HOST, MPD_PORT)
            self.connected = True
        except ConnectionError as e:
            self.connected = False
            print(f"[MPD] Verbindung fehlgeschlagen: {e}")            

    def disconnect(self):
        try:
            self.client.close()
            self.client.disconnect()
        except Exception:
            pass
        self.connected = False

    def ensure_connected(self):
        if not self.connected:
            self.connect()
            return self.connected
        try:
            self.client.ping()
            return True
        except Exception:
            self.connected = False
            self.connect()
            return self.connected
        
    def toggle_play_pause(self):
        if not self.ensure_connected():
            return
        try:
            status = self.client.status()
            if status.get('state') == 'play':
                self.client.pause(1)
            else:
                self.client.pause(0)
        except CommandError:
            pass

    def next_track(self):
        if not self.ensure_connected():
            return
        try:
            self.client.next()
        except CommandError:
            pass

    def prev_track(self):
        if not self.ensure_connected():
            return
        try:
            self.client.previous()
        except CommandError:
            pass

    def shuffle_play(self):
        if not self.ensure_connected():
            return
        try:
            self.client.clear()
            self.client.add("/")
            self.client.random(1)
            self.client.play()
        except CommandError as e:
            print(f"[MPD] shuffle_play: {e}")

    def play_pos(self, pos):
        if not self.ensure_connected():
            return
        try:
            self.client.play(pos)
        except CommandError:
            pass

    def clear_queue(self):
        if not self.ensure_connected():
            return
        try:
            self.client.clear()
        except CommandError:
            pass

    def add_file(self, filepath):
        if not self.ensure_connected():
            return
        try:
            self.client.add(filepath)
        except CommandError:
            pass

    def list_directory(self, path=""):
        if not self.ensure_connected():
            return []
        try:
            return self.client.lsinfo(path)
        except CommandError:
            return []  

    def get_status(self):
        if not self.ensure_connected():
            return {}
        try:
            s = self.client.status()
            return {
                'state': s.get('state', 'stop'),
                'volume': int(s.get('volume', 0)),
                'elapsed': float(s.get('elapsed', 0)),
                'duration': float(s.get('duration', 0)),
                'random': s.get('random', '0') == '1',
                'repeat': s.get('repeat', '0') == '1',
                'single': s.get('single', '0') == '1',
            } 
        except (CommandError, ValueError):
            return {}

    def get_current_song(self):
        if not self.ensure_connected():
            return {}
        try:
            song = self.client.currentsong()
            if not song:
                return {}
            return {
                'title': song.get('title', song.get('file', '?').split('/')[-1]),
                'artist': song.get('artist', ''),
                'file': song.get('file', ''),
            }
        except CommandError:
            return {}

    def set_volume(self, volume):
        if not self.ensure_connected():
            return
        try:
            self.client.setvol(max(0, min(100, int(volume))))
        except CommandError:
            pass  

    def set_random(self, enabled):
        if not self.ensure_connected():
            return
        try:
            self.client.random(1 if enabled else 0)
        except CommandError:
            pass

    def set_repeat(self, enabled):
        if not self.ensure_connected():
            return
        try:
            self.client.repeat(1 if enabled else 0)
        except CommandError:
            pass

    def set_single(self, enabled):
        if not self.ensure_connected():
            return
        try:
            self.client.single(1 if enabled else 0)
        except CommandError:
            pass
            
                    