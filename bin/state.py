# Internal Libs

# External Libs

# Local Modules

class State:
    """Controlls the conditions that put the DE into a certain state and the conditions that allow a state change."""
        
    def __init__(self, change_req=0):
        # We store the state in an integer to avoid large string commparasons and complect structures
        # Or Enums, and insted use practicaly free i32 comparasons. Look below for the state legend:

            # 0 - Boot
            # 1 - Selection
            # 2 - playing
            # 3 - viulization

        self.state = 0 # Set to boot when class is constucted

    def get_state(self):
        return self.state

    def change_req(self, change_req):
        """Pass a change request arg and include the requested new state."""
        
        self.state = change_req
        return self.state