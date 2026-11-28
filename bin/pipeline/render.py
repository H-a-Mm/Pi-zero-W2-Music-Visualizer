# Internal Libs

# External Libs
import glfw

# Local Modules
from bin.pipeline.elemets.background.background import Background
from bin.pipeline.elemets.icon.icon import Icon
from bin.pipeline.elemets.boot_logo.boot_logo import Boot_Logo
from bin.state import State
from utils.tools import Load
from utils.input import Input


class Render:
    def __init__(self, ctx, tag, window):
        self.ctx = ctx
        self.window = window
        self.songs = tag

        self.background = Background(self.ctx)
        self.icon = Icon(self.ctx, self.songs, self.window)
        self.boot_logo = Boot_Logo(self.ctx, self.window)
        
        self.load = Load()
        self.input = Input()

        self.state_cont = State() # State controller 

        self.dt = 0

        self.cover_index = 2
        self.current_color = (22, 22, 22)

        self.input_interval = 0.5
        self.move_keys_down = {
            glfw.KEY_W: False,
            glfw.KEY_S: False,
        }
        self.move_repeat_timers = {
            glfw.KEY_W: 0.0,
            glfw.KEY_S: 0.0,
        }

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

    def select_seq(self, dt):
        """Render the music selection sequense"""
        self.state = self.state_cont.get_state()
    
        for key, action in (
            (glfw.KEY_W, "move up"),
            (glfw.KEY_S, "move down"),
        ):
            is_down = glfw.get_key(self.window, key) == glfw.PRESS
            was_down = self.move_keys_down[key]
        
            if is_down and not was_down:
                print(action)
                self.move_repeat_timers[key] = self.input_interval
            elif is_down:
                self.move_repeat_timers[key] -= dt
        
                if self.move_repeat_timers[key] <= 0.0:
                    print(action)
                    self.move_repeat_timers[key] = self.input_interval
            else:
                self.move_repeat_timers[key] = 0.0
        
            self.move_keys_down[key] = is_down
    
        self.select_cover(self.cover_index)
    
        self.background.render(self.state, current_color=self.current_color)
        self.icon.render(self.cover_index)

    def render(self, dt): # Import delta time every frame

        match self.state_cont.get_state():
            case 0: self.boot_seq(dt)
            case 1: self.select_seq(dt)
