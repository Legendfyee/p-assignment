class Pit():
    """
    Represents a bottomless pit hazard in a room.
    """
    def __init__(self, room):
        """
        Initializes a pit in a specific room.
        
        :param room: The Room object containing the pit (Room)
        :return: (None)
        """
        self.current_room = room
    def interact(self, game):
        """
        Triggers pit hazard effect on the player using the game engine's death handler.
        
        :param game: The WumpusGame instance (WumpusGame)
        :return: description of the event (str)
        """
        return game.trigger_death("You fell into the bottomless pit and died!")