# Internal Libs

# External Libs
import numpy as np
import moderngl

# Local Modules
from utils.tools import Load

class Background:

    @classmethod
    def __init__(cls, ctx):
        cls.ctx = ctx
        cls.load = Load()
        cls.load.config(cls.ctx) # Bind the load class

        cls.program = cls.load.shaders(
            "bin/pipeline/elemets/background/shaders/bg.vert",
            "bin/pipeline/elemets/background/shaders/bg.frag"
        )

        cls.vertices = np.array([
            -1.0, -1.0, 0.0, 0.0,
             1.0, -1.0, 1.0, 0.0,
            -1.0,  1.0, 0.0, 1.0,
             1.0,  1.0, 1.0, 1.0,
        ], dtype='f4')

        cls.vbo = cls.ctx.buffer(
            cls.vertices.tobytes()
        )

        cls.vao = cls.ctx.vertex_array(
            cls.program,
            [(cls.vbo, '2f 2f', 'in_pos', 'in_uv')]
        )

        cls.uTime = 1.0
        cls.uScrollSpeed = 0.015
        cls.uDarkColor = [5, 5, 5]
        cls.uLightColor = [22, 22, 22]

        cls.target_color = tuple(cls.uLightColor)
        cls.target_dark_color = tuple(cls.uDarkColor)
        cls.transition_start_light = tuple(cls.uLightColor)
        cls.transition_start_dark = tuple(cls.uDarkColor)
        cls.color_t = 1.0

    @classmethod
    def transition_col(cls, current_color):
        if current_color is None:
            return
    
        current_color = tuple(max(0, min(255, int(c))) for c in current_color)
    
        if current_color != cls.target_color:
            cls.transition_start_light = tuple(cls.uLightColor)
            cls.transition_start_dark = tuple(cls.uDarkColor)
    
            cls.target_color = current_color
            cls.target_dark_color = tuple(max(0, c - 30) for c in current_color)
            cls.color_t = 0.0
    
        if cls.color_t < 1.0:
            cls.color_t = min(1.0, cls.color_t + 0.009)
    
            dark_t = cls.color_t
            dark_t = dark_t * dark_t * (3.0 - 2.0 * dark_t)
    
            t = 1.0 - (1.0 - cls.color_t) ** 3
            
            cls.uDarkColor = [
                int(start + (target - start) * t)
                for start, target in zip(cls.transition_start_dark, cls.target_dark_color)
            ]
            
            cls.uLightColor = [
                int(start + (target - start) * t)
                for start, target in zip(cls.transition_start_light, cls.target_color)
            ]

    @classmethod
    def render(cls, state, current_color=None):
        cls.uTime += 0.03

        cls.transition_col(current_color)

        cls.program["uTime"].value = cls.uTime
        cls.program["uScrollSpeed"].value = cls.uScrollSpeed

        cls.program["uDarkColor"].value = tuple(c / 255.0 for c in cls.uDarkColor)

        cls.program["uLightColor"].value = tuple(c / 255.0 for c in cls.uLightColor)

        cls.vao.render(moderngl.TRIANGLE_STRIP)