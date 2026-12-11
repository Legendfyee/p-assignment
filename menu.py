from game_engine import Game_engine

class Menu:
    """
    Handles the start menu and terminal game loop.
    """
    def __init__(self, map_filename="sqrubben.csv"):
        """
        Initializes the menu launcher with a map filename.

        :param map_filename: Path to the CSV map file (str)
        :return: (None)
        """
        self.map_filename = map_filename
    def start(self):
        """
        Displays the start menu in the terminal with error handling.

        :return: (None)
        """
        print("=== VÄLKOMMEN TILL WUMPUS ===")
        print("1. Starta spel")
        print("2. Avsluta")
        try:
            choice = input("Ditt val (1/2): ").strip()
            if choice == "2":
                print("Avslutar spelet.")
                return
            if choice == "1": 
                self.run_terminal()
            else:
                print("Ogiltigt val, startar spelet i standardläge.")
                self.run_terminal()
        except Exception as e:
            print(f"Ett oväntat fel inträffade: {e}")
    def play_round(self, difficulty):
        """
        Runs a single game session until win or loss.

        :param difficulty: Chosen difficulty level ('Lätt', 'Normal', or 'Svår') (str)
        :return: (None)
        """
        try:
            game = Game_engine(self.map_filename, difficulty)
        except (FileNotFoundError, ValueError) as e:
            print(f"Kritiskt fel: {e}")
            return
        while not game.game_over:
            print("\n-------------------------------------------")
            print(f"Rum: {game.player.current_room.room_id} | Pilar: {game.player.arrows}")
            for warning in game.get_warnings():
                print(f"-> {warning}")
            # Build a readable label for each available exit, for example, "N: rum 2" or "Ö: rum 1".
            exits_info = [
                f"{direction}: rum {room.room_id}"
                for direction, room in game.player.current_room.exits.items()
            ]
            print("Tillgängliga gångar:", ", ".join(exits_info))
            action = input("Vill du förflytta dig eller skjuta (F/S)? ").strip().upper()
            if action == "F":
                direction = input("Vilken riktning (N, Ö, S, V)? ").strip().upper()
                print(game.handle_player_move(direction))
            elif action == "S":
                dirs = input("Ange upp till 3 riktningar (t.ex. N Ö S): ").strip().upper().split()
                # Keep only valid cardinal directions and cap the arrow path at 3 steps, meaning that even if the player chooses 5 different directions to shoot in
                # it will only fire in the first 3.
                valid_dirs = [d for d in dirs if d in ("N", "Ö", "S", "V")][:4]
                print(game.shoot_arrow(valid_dirs))
            else:
                print("Ogiltigt val. Skriv F för att flytta eller S för att skjuta.")
        if not game.player.is_alive:
            print("Spelet är slut, du dog.")
    def run_terminal(self):
        """
        Starts the terminal version of the game and runs replayable rounds.

        :return: (None)
        """
        print("\nStartar terminalversion...")
        while True:
            difficulty = input("Välj svårighetsgrad (Lätt / Normal / Svår): ").strip().capitalize()
            if difficulty not in ("Lätt", "Normal", "Svår"):
                difficulty = "Normal"
            self.play_round(difficulty)
            while True:
                play_again = input("\nVill du spela igen (J/N)? ").strip().upper()
                if play_again == "J":
                    break
                elif play_again == "N":
                    print("Tack för att du spelade!")
                    return
                else:
                    print("Ogiltigt svar, försök igen! ")