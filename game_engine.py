import random
from room import Room
from player import Player
from wumpus import Wumpus
from pit import Pit
from bats import Bats

class WumpusGame:
    """
    Main game engine Class coordinating map matrix, player and modular hazards.
    """
    def __init__(self, filename, difficulty="Normal"):
        """
        Initializes the game, loads the map matrix and places out the hazards for the game.
        
        :param filename: Path to the CSV map file (str)
        :param difficulty: Chosen difficulty level, e.g., 'Normal' or 'Svår' (str)
        :return: (None)
        """
        self.difficulty = difficulty
        self.matrix = []
        self.rooms = {}
        self.player = None
        self.wumpus = None
        self.game_over = False
        
        self.load_matrix(filename)
        self.place_hazards()
    
    def load_matrix(self, filename):
        """
        Reads room conections from a CSV file into a 2D matrix structure.
        
        :param filename: Name of the CSV file (str)
        :return: (None)
        """
        try:
            with open(filename,'r', encoding='utf-8') as file:
                for room_id, line in enumerate(file):
                    line = line.strip()
                    if not line:
                        continue
                    parts = [int(x) for x in line.split(';')]
                    self.matrix.append(parts)
                    self.rooms[room_id] = Room(room_id)
        except FileNotFoundError:
            raise FileNotFoundError(f"Kunde inte hitta kartfilen: '{filename}'.")
        except ValueError as error:
            raise ValueError(f"Fel på dataformatet i CSV-filen: {error}")
        directions = ['N', 'Ö', 'S', 'V']
        for r_id, row in enumerate(self.matrix):
            for col_idx, target_id in enumerate(row):
                dir_key = directions[col_idx]
                self.rooms[r_id].add_exit(dir_key, self.rooms[target_id])
    def place_hazards(self):
        """
        Randomly places player, Wumpus, pits and bats in valid rooms safely.
        
        :return: (None)
        """
        valid_ids = list(self.rooms.keys())
        random.shuffle(valid_ids)
        start_id = valid_ids.pop()
        self.player = Player(self.rooms[start_id])
        
        wumpus_id = valid_ids.pop()
        wumpus_room = self.rooms[wumpus_id]
        self.wumpus = Wumpus(wumpus_room)
        wumpus_room.hazards = self.wumpus
        
        hole_prob = 0.25 if self.difficulty == 'Svår' else 0.20
        bats_prob = 0.35 if self.difficulty == 'Svår' else 0.30
        
        for r_id in valid_ids:
            r = self.rooms[r_id]
            rand_val = random.random()
            if rand_val < hole_prob:
                r.hazard = Pit(r)
            elif rand_val < hole_prob + bats_prob:
                r.hazards = Bats(r)
    def trigger_death(self, message):
        """
        Handles the player death and ends the game.
        
        :param message: Description of the fatal event (str)
        :return: The message (str)
        """
        self.player.handle_death()
        self.game_over = True
        return message
    