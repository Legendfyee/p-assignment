class Player:
    """
    Tracks the player's position, arrows, and alive status in the game.
    """
    def __init__(self, start_room):
        """
        Initializes the player in a starting room with arrows and alive status.
        
        :param start_room: The Room object where the player starts (Room
        :return: (None)
        """
        self.current_room = start_room
        self.arrows = 50
        self.is_alive = True
    def move(self, direction):
        """
        Moves the player to an adjacent room in the specified direction.
        
        :param direction: Cardinal directions ("N", "Ö", "S", "V") (str)
        :return: True if movement succeeded, False otherwise (bool)
        """
        neighbor = self.current_room.get_neighbor(direction)
        if neighbor:
            self.current_room = neighbor
            return True
        else:
            return False
    def handle_death(self):
        """
        Handles the player's death by setting the alive status to False.
        
        :return: (None)
        """
        self.is_alive = False
    def use_arrow(self):
        """
        Reduces the player's arrow count by 1 when shooting.
        
        :return: True if an arrow was used, False if out of arrows (bool)
        """
        if self.arrows > 0:
            self.arrows -= 1
            return True
        else:
            return False