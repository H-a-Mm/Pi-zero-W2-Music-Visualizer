# Internal Libs

# External Libs

# Local Modules
from bin.pipeline.elemets.background.background import Background
from bin.pipeline.elemets.icon.icon import Icon
from utils.tools import Load

class Render:
    def __init__(self, ctx, tag, window):
        self.ctx = ctx
        self.songs = tag

        self.background = Background(self.ctx)
        self.icon = Icon(self.ctx, self.songs, window)
        self.load = Load()

        self.cover_index = 2
        self.current_color = (22, 22, 22)
        self.select_cover(self.cover_index)

    def select_cover(self, index):
        if not 0 <= index < len(self.songs):
            raise IndexError(f"Cover index {index} is out of range")

        self.cover_index = index
        cover_bytes = self.songs[index].get("cover")

        if cover_bytes:
            colors = self.load.cover_colors(cover_bytes)
            if colors:
                self.current_color = colors[1] if len(colors) > 1 else colors[0]

    def render(self, state):
        self.background.render(state, current_color=self.current_color)
        self.icon.render(self.cover_index)
