import random
class Bats:
    """
    Represents the bats that can transport the player to a random room that is safe.
    """
    def __init__(self, room):
        """
        Initializes the bats in a specific room.
        
        :param room: The Room object containing the bats (Room)
        :return: (None)
        """
        self.current_room = room
    def interact(self, game):
        """
        Triggers bats effect on the player, avoiding rooms with the Wumpus or the pits.
        
        :param game: The WumpusGame instance (WumpusGame)
        :return: Description of the event (str)
        """
        #Find all rooms that doesnt have a hazard like pit or Wumpus.
        safe_rooms = []
        for room in game.rooms.values():
            hazard = room.hazard
            if hazard is None:
                safe_rooms.append(room)
        #if the list were to be empty this will be a fallback.
        if not safe_rooms:
            safe_rooms = list(game.rooms.values())
        #Now choosing the random room.
        target_room = random.choice(safe_rooms)
        game.player.current_room = target_room
        return f"The bats moved you to room {target_room.room_id}."