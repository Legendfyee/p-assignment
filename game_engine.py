import random
from room import Room
from player import Player
from wumpus import Wumpus
from pit import Pit
from bats import Bats

class Game_engine:
    """
    Main game engine class coordinating map matrix, player and modular hazards.
    """
    def __init__(self, filename, difficulty="Normal"):
        """
        Initializes the game, loads the map matrix and places out the hazards for the game.
        
        :param filename: Path to the CSV map file (str)
        :param difficulty: Chosen difficulty level, e.g., 'Normal' or 'Svår' (str)
        :param wumpus_moves (int): Move counter used as a turn buffer for Wumpus movement on 'Svår'.
        :return: (None).
        """
        self.difficulty = difficulty
        self.matrix = []
        self.rooms = {}
        self.player = None
        self.wumpus = None
        self.game_over = False
        self.wumpus_moves = 0
        self.load_matrix(filename)
        self.place_hazards()
    def load_matrix(self, filename):
        """
        Reads room connections from a CSV file into a 2D matrix structure.

        :param filename: Name of the CSV file (str)
        :return: (None)
        """
        #Opens the CSV map file, 'with' closes the file automatically.
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                #I used enumerate to get both the line index (room_id) and the line text
                #(ref: https://www.w3schools.com/python/ref_func_enumerate.asp)
                for room_id, line in enumerate(file):
                    line = line.strip()
                    if not line:
                        continue
                    #This part was new for me but I convert semicolon-separated IDs into a list of integers.
                    #parts = [int(x) for x in line.split(';')] and therfore i chose not to use it.
                    #(ref for part above but i couldn't fully understand it: 
                    #Python Software Foundation, Python Tutorial - 5.1.3. List Comprehensions & str.split).
                    parts = []
                    for x in line.split(';'):
                        parts.append(int(x))
                    self.matrix.append(parts)
                    self.rooms[room_id] = Room(room_id)
        except FileNotFoundError:
            raise FileNotFoundError(f"Kunde inte hitta kartfilen: '{filename}'.")
        except ValueError as error:
            raise ValueError(f"Fel på dataformatet i CSV-filen: {error}")
        directions = ['N', 'Ö', 'S', 'V']
        #Outer loop: r_id is the room ID (row index), row holds neighboring room IDs.
        for r_id, row in enumerate(self.matrix):
            #Inner loop: col_idx (0..3) maps the cardinal direction, target_id is the destination room.
            for col_idx, target_id in enumerate(row):
                dir_key = directions[col_idx]
                self.rooms[r_id].add_exit(dir_key, self.rooms[target_id])
    def check_game_over(self):
        """
        Checks whether the game has already ended.

        :return: Error message if game is over, otherwise None (str / None)
        """
        if self.game_over:
            return "Spelet är redan slut."
        return None
    def place_hazards(self):
        """
        Randomly places player, Wumpus, pits and bats in valid rooms safely.
        :return: (None)
        """
        valid_ids = list(self.rooms.keys())
        random.shuffle(valid_ids)
        start_id = valid_ids.pop()
        self.player = Player(self.rooms[start_id])
        min_distance = 3 if self.difficulty == "Svår" else 1 #I got annoyed by how sometimes the Wumpus would just spawn right next to you.
        distances = self.distances_from(self.player.current_room)
        candidate_rooms = []
        for r_id in valid_ids:
            room = self.rooms[r_id]
            if distances.get(room, 0) >= min_distance:
                candidate_rooms.append(room)
        if candidate_rooms:
            wumpus_room = random.choice(candidate_rooms)
            valid_ids.remove(wumpus_room.room_id)
        else:
            wumpus_id = valid_ids.pop()
            wumpus_room = self.rooms[wumpus_id]
        self.wumpus = Wumpus(wumpus_room)
        wumpus_room.hazard = self.wumpus
        hole_prob = 0.25 if self.difficulty == "Svår" else 0.20
        bats_prob = 0.35 if self.difficulty == "Svår" else 0.30
        for r_id in valid_ids:
            r = self.rooms[r_id]
            rand_val = random.random()
            if rand_val < hole_prob:
                r.hazard = Pit(r)
            elif rand_val < hole_prob + bats_prob:
                r.hazard = Bats(r)
    def trigger_death(self, message):
        """
        Handles the player death and ends the game.

        :param message: Description of the fatal event (str)
        :return: The message (str)
        """
        self.player.handle_death()
        self.game_over = True
        return message
    def get_warnings(self):
        """
        Detects if there are hazards in neighboring rooms.

        :return: A list of warning messages (list)
        """
        warnings = []
        pit_warning = "Du känner vinddrag!"
        bats_warning = "Du hör fladdermöss!"
        wumpus_warning = "Du känner lukten av Wumpus!"
        for neighbour in self.player.current_room.exits.values():
            if isinstance(neighbour.hazard, Pit) and pit_warning not in warnings:
                warnings.append(pit_warning)
            elif isinstance(neighbour.hazard, Bats) and bats_warning not in warnings:
                warnings.append(bats_warning)
            elif isinstance(neighbour.hazard, Wumpus) and wumpus_warning not in warnings:
                warnings.append(wumpus_warning)
        return warnings
    def handle_player_move(self, direction):
        """
        Handles player movement and potential hazards in the new room.

        :param direction: Cardinal direction ("N", "Ö", "S", "V") (str)
        :return: A message describing the event (str)
        """
        game_over_msg = self.check_game_over()
        if game_over_msg:
            return game_over_msg
        if not self.player.move(direction):
            return "Det finns ingen gång i den riktningen!"
        current = self.player.current_room
        met_wumpus = False
        if current.hazard:
            met_wumpus = isinstance(current.hazard, Wumpus)
            message = current.hazard.interact(self)
        else:
            message = f"Du förflyttade dig till rum {current.room_id}."
        if self.difficulty == "Svår" and not self.game_over and not met_wumpus:
            self.wumpus_moves += 1
            if self.wumpus_moves % 2 == 1 and self.move_wumpus_closer():
                return "Wumpus smög in i ditt rum och åt upp dig!"
        return message
    def move_wumpus_closer(self):
        """
        Moves the Wumpus one step closer to the player.

        :return: True if the Wumpus caught and killed the player, otherwise False (bool)
        """
        next_room = self.wumpus.move_closer(self.player.current_room)
        if not next_room:
            return False
        self.wumpus.current_room.hazard = None
        self.wumpus.current_room = next_room
        self.wumpus.current_room.hazard = self.wumpus
        if self.wumpus.current_room == self.player.current_room:
            self.trigger_death("Wumpus smög in i ditt rum och åt upp dig!")
            return True
        return False
    def distances_from(self, start_room):
        """
        Calculates the shortest number of room steps from start_room to reachable rooms.

        :param start_room: Starting Room object
        :return: Dictionary mapping Room object to step distance (dict)
        """
        distances = {start_room: 0}
        queue = [start_room]
        index = 0
        while index < len(queue):
            current = queue[index]
            index += 1
            current_dist = distances[current]
            for neighbor in current.exits.values():
                if neighbor not in distances:
                    distances[neighbor] = current_dist + 1
                    queue.append(neighbor)
        return distances
    def shoot_arrow(self, directions):
        """
        Fires an arrow through up to three rooms in specified directions.

        :param directions: A list of cardinal directions (list)
        :return: A message describing the arrow's result (str)
        """
        game_over_msg = self.check_game_over()
        if game_over_msg:
            return game_over_msg
        if not self.player.use_arrow():
            return "Du har inga pilar kvar!"
        curr = self.player.current_room
        for d in directions:
            nxt = curr.get_neighbor(d)
            if nxt:
                curr = nxt
            if curr == self.wumpus.current_room:
                self.game_over = True
                return "GRATTIS! Du träffade Wumpus och vann!"
            if curr == self.player.current_room:
                return self.trigger_death("Pilen vände och träffade dig själv!")
        return "Pilen flög iväg utan att träffa något."
