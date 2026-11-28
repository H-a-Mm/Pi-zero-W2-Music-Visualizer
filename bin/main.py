# Internal Libs

# External Libs
import glfw
import moderngl

# Local Modules
from bin.pipeline.render import Render # relitive from root
from bin.state import State
from utils.input import Input
from utils.tools import Read, Load


class Main:
    def __init__(self):
        if not glfw.init():
            return

        self.win = glfw.create_window(960, 320, "visualizer", None, None) # When display is connected, change to run in full screen.
        if not self.win:
            glfw.terminate()
            return

        glfw.make_context_current(self.win)
        self.ctx = moderngl.create_context()

        self.input = Input()
        self.read = Read()

        self.state_cont = State() # State controller

        self.tag = self.read.tag("music/")
        self.render = Render(self.ctx, self.tag, self.win)

        width, height = glfw.get_framebuffer_size(self.win)
        self.ctx.viewport = (0, 0, width, height)

        self.ctx.enable(moderngl.BLEND) # Enable OpenGL Context

        self.state =  self.state_cont.get_state() # returns the boot state

        if not self.win:
            print("Error assinging window to the system enviorment, check your display env var.")

        self.ctx.enable(moderngl.BLEND)
        self.ctx.blend_func = moderngl.SRC_ALPHA, moderngl.ONE_MINUS_SRC_ALPHA

    def run(self):

        last_time = glfw.get_time()
        
        while not glfw.window_should_close(self.win):
            now = glfw.get_time()
            dt = now - last_time # Delta time
            last_time = now
            
            self.ctx.clear(0.0, 0.0, 0.0)

            if self.input.check(self.win, glfw.KEY_ESCAPE): glfw.terminate()
            self.render.render(dt)

            glfw.swap_buffers(self.win)
            glfw.poll_events()

        glfw.terminate()

if __name__ == "__main__":
    engine = Main()
    engine.run()
