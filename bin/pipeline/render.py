# Internal Libs

# External Libs

# Local Modules
from bin.pipeline.elemets.background.background import Background
from bin.pipeline.elemets.icon.icon import Icon
from bin.pipeline.elemets.boot_logo.boot_logo import Boot_Logo
from bin.state import State
from utils.tools import Load


class Render:
    def __init__(self, ctx, tag, window):
        self.ctx = ctx
        self.songs = tag

        self.background = Background(self.ctx)
        self.icon = Icon(self.ctx, self.songs, window)
        self.boot_logo = Boot_Logo(self.ctx, window)
        
        self.load = Load()

        self.state_cont = State() # State controller 

        self.dt = 0

        self.cover_index = 1
        self.current_color = (22, 22, 22)

    def select_cover(self, index):
        if not 0 <= index < len(self.songs):
            raise IndexError(f"Cover index {index} is out of range")

        self.cover_index = index
        cover_bytes = self.songs[index].get("cover")

        if cover_bytes:
            colors = self.load.cover_colors(cover_bytes)
            if colors:
                self.current_color = colors[1] if len(colors) > 1 else colors[0]

    def boot_seq(self, dt):
        if self.boot_logo.finished:
            self.state_cont.change_req(1)
            return
    
        self.state = self.state_cont.get_state()
        self.background.render(self.state, current_color=self.current_color)
        self.boot_logo.render(dt)

    def select_seq(self):
        """Render the music selection sequense"""
        self.state = self.state_cont.get_state()
        
        self.select_cover(self.cover_index)
        
        self.background.render(self.state, current_color=self.current_color)
        self.icon.render(self.cover_index)

    def render(self, dt): # Import delta time every frame

        match self.state_cont.get_state():
            case 0: self.boot_seq(dt)
            case 1: self.select_seq()
