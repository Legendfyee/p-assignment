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
        safe_rooms = []
        for room in game.rooms.values():
            hazard = room.hazard
            if hazard is None or type(hazard).__name__ not in ("Wumpus", "Pit"):
                safe_rooms.append(room)
        if not safe_rooms:
            safe_rooms = list(game.rooms.values())
        target_room = random.choice(safe_rooms)
        game.player.current_room = target_room
        return f"Fladdermössen flyttar dig till {target_room.room_id}."