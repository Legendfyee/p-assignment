from menu import GameLauncher

def main():
    """
    Main function that starts the game menu system.

    :return: (None)
    """
    launcher = GameLauncher("sqrubben.csv")
    launcher.start()
if __name__ == "__main__":
    main()