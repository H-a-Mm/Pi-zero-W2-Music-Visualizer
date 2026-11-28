# Internal Libs

# External Libs
import numpy as np
import glfw
import moderngl

# Local Modules
from utils.tools import Load


class Boot_Logo:
    def __init__(self, ctx, window):
        self.ctx = ctx
        self.load = Load()
        
        self.load.config(ctx)
        
        self.texture = self.load.texture("boot_logo", "assets/boot_logo.png")
        self.texture.use(location=1) # Bind at location 1 becuase location 0 is already teken by album cover textures

        self.program = self.load.shaders(
            "bin/pipeline/elemets/boot_logo/shaders/boot_logo.vert",
            "bin/pipeline/elemets/boot_logo/shaders/boot_logo.frag",
        )

        self.finished = False
        self.released = False

         # Program bindings
        self.program["image"].value = 1
        self.alpha = 0.0
        self.elapsed = 0.0

        window_size = glfw.get_window_size(window)

        half_y = 0.75
        half_x = half_y * (window_size[1] / window_size[0])

        self.vertices = np.array([
            -half_x, -half_y, 0.0, 1.0,
             half_x, -half_y, 1.0, 1.0,
            -half_x,  half_y, 0.0, 0.0,
             half_x,  half_y, 1.0, 0.0,
        ], dtype="f4")

        self.vbo = ctx.buffer(self.vertices.tobytes())
        self.vao = ctx.vertex_array(
            self.program,
            [(self.vbo, "2f 2f", "in_pos", "in_uv")],
        )

    def render(self, dt):
        if self.finished:
            return
    
        self.elapsed += dt

        wait = 1.0
        fade_in = 0.75
        hold = 3.0
        fade_out = 0.75
        total_time = wait + fade_in + hold + fade_out
        
        if self.elapsed < wait:
            self.alpha = 0.0
        elif self.elapsed < wait + fade_in:
            self.alpha = (self.elapsed - wait) / fade_in
        elif self.elapsed < wait + fade_in + hold:
            self.alpha = 1.0
        elif self.elapsed < total_time:
            self.alpha = 1.0 - (self.elapsed - wait - fade_in - hold) / fade_out
        else:
            self.alpha = 0.0
            self.finished = True
            self.release()
            return
            
        self.program["uAlpha"].value = max(0.0, min(1.0, self.alpha))
        self.texture.use(location=1)
        self.vao.render(moderngl.TRIANGLE_STRIP)

    def release(self):
        if self.released:
            return
    
        self.vao.release()
        self.vbo.release()
        self.texture.release()
        self.program.release()
        self.released = True