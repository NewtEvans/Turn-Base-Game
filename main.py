from character import Character
from UI import UI


def main():

    char1 = Character("Boni", 5, 6)
    char2 = Character("Doni", 7, 4)
    ui = UI(char1, char2)

    ui.fight_round()


if __name__ == "__main__":
    main()
