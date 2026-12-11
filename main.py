from menu import Menu

def main():
    """
    Main function that starts the game menu system.

    :return: (None)
    """
    launcher = Menu("sqrubben.csv")
    launcher.start()
if __name__ == "__main__":
    main()