# Internal Libs

# External Libs
import numpy as np
import moderngl
import glfw

# Local Modules
from utils.tools import Load


class Icon:
    def __init__(self, ctx, songs, window):
        self.ctx = ctx
        self.load = Load()
        self.load.config(ctx)

        self.program = self.load.shaders(
            "bin/pipeline/elemets/icon/shaders/icon.vert",
            "bin/pipeline/elemets/icon/shaders/icon.frag",
        )

        self.window_size = glfw.get_window_size(window)

        half_y = 0.75
        aspect = self.window_size[1] / self.window_size[0]
        
        shadow_pad = half_y * 0.30
        shadow_half_y = half_y + shadow_pad
        shadow_half_x = shadow_half_y * aspect
        
        center_x = -0.5
        
        vertices = np.array([
             center_x + shadow_half_x, -shadow_half_y, 0.0, 1.0,
             center_x - shadow_half_x, -shadow_half_y, 1.0, 1.0,
             center_x + shadow_half_x,  shadow_half_y, 0.0, 0.0,
             center_x - shadow_half_x,  shadow_half_y, 1.0, 0.0,
        ], dtype="f4")

        self.vbo = ctx.buffer(vertices.tobytes())
        self.vao = ctx.vertex_array(
            self.program,
            [(self.vbo, "2f 2f", "in_pos", "in_uv")],
        )

        pad_uv = shadow_pad / (2.0 * shadow_half_y)
        self.program["uPad"].value = (pad_uv, pad_uv)

        self.song_covers = []
        for index, song in enumerate(songs):
            cover_bytes = song.get("cover")
            if cover_bytes:
                texture = self.load.texture_from_bytes(
                    f"song_cover_{index}", cover_bytes
                )
                self.song_covers.append(texture)
            else:
                self.song_covers.append(None)

        self.program["image"].value = 0

    def render(self, cover_index):
        texture = self.song_covers[cover_index]
        if texture is None:
            return

        texture.use(location=0)
        self.vao.render(moderngl.TRIANGLE_STRIP)