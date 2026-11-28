# Internal Libs

# External Libs

# Local Modules
from utils.tools import Read

class State:
    """Controlls the conditions that put the DE into a certain state and the conditions that allow a state change."""
        
    def __init__(self, change_req=0, music_dir="music/"):
        # We store the state in an integer to avoid large string commparasons and complect structures
        # Or Enums, and insted use practicaly free i32 comparasons. Look below for the state legend:

            # 0 - Boot
            # 1 - Selection
            # 2 - playing
            # 3 - viulization

        self.state = 0

        self.read = Read()
        self.songs = self.read.tag(music_dir) or []

        self.songs.sort(key=lambda song: (
            (song.get("artist") or "Unknown Artist").casefold(),
            (song.get("album") or "Unknown Album").casefold(),
            (song.get("title") or song.get("file") or "Unknown Title").casefold(),
        ))

        self.library = {}
        for index, song in enumerate(self.songs):
            artist = song.get("artist") or "Unknown Artist"
            album = song.get("album") or "Unknown Album"

            song["id"] = index
            self.library.setdefault(artist, {}).setdefault(album, []).append(song)

        self.current_song_index = 0 if self.songs else None

    def get_state(self):
        return self.state

    def change_req(self, change_req):
        """Change the visualizer state."""
        if change_req not in (0, 1, 2, 3):
            raise ValueError(f"Invalid state: {change_req}")

        self.state = change_req
        return self.state

    def get_current_song(self):
        if self.current_song_index is None:
            return None

        return self.songs[self.current_song_index]

    def change_song_req(self, song_index):
        """Select a song by its index in the sorted song list."""
        if not self.songs:
            self.current_song_index = None
            return None

        if not 0 <= song_index < len(self.songs):
            raise IndexError(f"Song index {song_index} is out of range")

        self.current_song_index = song_index
        return self.get_current_song()