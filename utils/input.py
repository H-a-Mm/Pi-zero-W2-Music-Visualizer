# Internal Libs

# External Libs
import glfw

# Local Modules


class Input:
    def check(self, win):
        if glfw.get_key(win, glfw.KEY_ESCAPE):
            glfw.terminate()