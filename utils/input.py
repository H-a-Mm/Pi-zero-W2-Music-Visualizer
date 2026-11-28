# Internal Libs

# External Libs
import glfw

# Local Modules


class Input:
    def check(self, win, key):
        if glfw.get_key(win, key):
            return True
        else: 
            return False