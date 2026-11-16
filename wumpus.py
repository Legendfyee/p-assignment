class Wumpus:
    """
    Represents the dangerous Wumpus lurking in the tunnels.
    """
    def __init__(self, room):
        """
        Initializess the Wumpus in a specific room.
        
        :param room: The Room object where the Wumpus starts (Room)
        :return: (None)
        """
        self.current_room = room
    def move_closer(self, player_room):
        """
        Moves the Wumpus one step closer to the player based on room ID proximity.
        
        :param player_room: The room object where the player currently is (Room)
        :return: The best neighboring Room object to move into, or None (Room/None)
        """
        neighbors = list(self.current_room.exits.values())
        if not neighbors:
            return None
        best_room = neighbors[0]
        min_distance = abs(best_room.room_id - player_room.room_id)
        for room in neighbors[1:]:
            distance = abs(room.room_id - player_room.room_id)
            if distance < min_distance:
                min_distance = distance
                best_room = room
        return best_room
    def interact(self, game):
        """
        Triggers Wumpus hazard effect on the player with the help of the game engine's death handler.
        
        :param game: The WumpusGame instance (WumpusGame)
        :return: Description of the event (str)
        """
        return game.trigger_death("You walked straight into the Wumpus's room and got eaten!")
        