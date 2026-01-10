from adventureLib import clear, getInput, createCharacter, save, load, pullChapter, character
from time import sleep

def debug(char: character):
    # Traits
    print(char.name)
    print(char.gender)
    print(char.hairColor)
    print(char.eyeColor)
    print(char.skinColor)
    print(char.height)

    # Stats
    print(char.strength)
    print(char.intellect)
    print(char.dexterity)

if __name__ == "__main__":
    print("Welcome to the Choose Your Adventure Template")
    print("---------------------------------------------")
    print("[1] Start")
    print("[2] Load")
    print("[3] Exit")
    start = getInput(3)
    # Start Game menu
    if start == 1:
        clear()
        sleep(0.5)
        print("Let's make your character!")
        myChar = createCharacter()
        # Sleeps to prevent unwanted input
        sleep(0.5)
        # Saves it to a .txt file, overwriting one of the same name.
        save(myChar)
    elif start == 2:
        # Takes to the loading dialogue
        clear()
        sleep(0.5)
        myChar = load()
        debug(myChar)
    elif start == 3:
        sleep(0.5)
        clear()
    else:
        print(start)

'''testChar = character('test', 'male', 'white', 'grey', 'pale', 'very tall')
pullChapter("Chapter 1","test", testChar)'''