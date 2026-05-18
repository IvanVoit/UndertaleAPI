import requests
from IPython.display import Image, display
from diccionario import characters

empty = ""

def show_image(name):
    if "image" in characters[name]:
        try:
            if characters[name]["image"] == empty:
                print("No image available for this character.")
                return
            response = requests.get(characters[name]["image"])
            if response.status_code == 200:
                print("\n")
                display(Image(response.content))
            else:
                print("Image not found.")
        except Exception as e:
            print(f"Error fetching image: {e}")
    else:
        print("No image available for this character.")

def add_character():

    name = input("\nName: ")
    type = input("Type: ")
    ability = input("Ability: ")
    appearances = input("Appearances: ")
    attitude = input("Attitude: ")
    hp = input("HP: ")
    at = input("AT: ")
    df = input("DF: ")
    image = input("Image URL: ")

    characters[name.lower()] = {
        "type": type,
        "ability": ability,
        "appearances": appearances,
        "attitude": attitude,
        "hp": hp,
        "at": at,
        "df": df,
        "image": image
    }
    print(f"\n{name} has been added successfully.")

def search_character():
    search = input("\nWhat character you want to search? ")
    if search.lower() not in characters:
        while search.lower() not in characters:
            search = input("\nCharacter is not found. Try again: ")

    print("\n" + search.upper())
    show_image(search.lower())

def list_characters():
    listcharacters = int(input("\nWhat statistics do you want to list? (1-Type, 2-Appearances, 3-Attitude): "))
    if listcharacters == 1:
        try:
            listcharacters = int(input("\nWhat type of characters do you want to list? (1-Main character, 2-Boss, 3-Monster): "))
            if listcharacters == 1:
                for character in characters:
                    if "Main character" in characters[character]["type"]:
                        print("\n" + character.upper())
                        show_image(character)
            elif listcharacters == 2:
                for character in characters:
                    if "Boss" in characters[character]["type"]:
                        print(character.upper())
                        show_image(character)
            elif listcharacters == 3:
                for character in characters:
                    if "Monster" in characters[character]["type"]:
                        print(character.upper())
                        show_image(character)
        except Exception as e:
            print(f"Error: {e}")
    elif listcharacters == 2:
        listcharacters = input("\nWhat appearances do you want to list? (Ruins, Snowdin, Waterfall, Hotland, New Home, CORE, True Lab): ")
        try:
            for character in characters:
                if listcharacters in characters[character]["appearances"]:
                    print("\n" + character.upper())
                    show_image(character)
        except Exception as e:
            print(f"Error: {e}")
    elif listcharacters == 3:
        listcharacters = input("\nWhat attitude do you want to list? (Determined, Happy, Sad, Angry, Neutral): ")
        try:
            for character in characters:
                if listcharacters in characters[character]["attitude"].lower():
                    print(character.upper())
                    show_image(character)
        except Exception as e:
            print(f"Error: {e}")
def view_stats():
    search = input("\nWhat character you want to view stats? ")
    if search.lower() not in characters:
        while search.lower() not in characters:
            search = input("\nCharacter is not found. Try again: ")
    show_image(search.lower())
    print(search)
    print(f"Type: {characters[search.lower()]['type']}")
    if "ability" in characters[search.lower()]:
        print(f"Ability: {characters[search.lower()]['ability']}")
    print(f"Appearances: {characters[search.lower()]['appearances']}")
    if "attitude" in characters[search.lower()]:
        print(f"Attitude: {characters[search.lower()]['attitude']}")
    if "hp" in characters[search.lower()]:
        print(f"HP: {characters[search.lower()]['hp']}")
    if "at" in characters[search.lower()]:
        print(f"AT: {characters[search.lower()]['at']}")
    if "df" in characters[search.lower()]:
        print(f"DF: {characters[search.lower()]['df']}")

def update_character():
    search = input("\nWhat character you want to update? ")
    if search.lower() not in characters:
        while search.lower() not in characters:
            search = input("\nCharacter is not found. Try again: ")
    name = input("\nName: ")
    type = input("Type: ")
    ability = input("Ability: ")
    appearances = input("Appearances: ")
    attitude = input("Attitude: ")
    hp = input("HP: ")
    at = input("AT: ")
    df = input("DF: ")
    image = input("Image URL: ")

    characters[name.lower()] = {
        "type": type,
        "ability": ability,
        "appearances": appearances,
        "attitude": attitude,
        "hp": hp,
        "at": at,
        "df": df,
        "image": image
    }
    print(f"\n{search} has been updated successfully.")

def remove_character():
    search = input("\nWhat character you want to remove? ")
    if search.lower() not in characters:
        while search.lower() not in characters:
            search = input("\nCharacter is not found. Try again: ")
    del characters[search.lower()]
    print(f"{search} has been removed successfully.")

option = -1
while option != 0:
  while option not in [0,1,2,3,4,5,6]:
    try:
        option = int(input("""\n=== Undertale Characters ===
                           
  1 - Add character
  2 - Search character
  3 - List characters
  4 - View stats
  5 - Update character
  6 - Remove character
  0 - Exit

  Choose an option between 0 and 6: """))

        if option == 1:
            add_character()

        elif option == 2:
            search_character()

        elif option == 3:
            list_characters()

        elif option == 4:
            view_stats()

        elif option == 5:
            update_character()

        elif option == 6:
            remove_character()
        if option != 0:
            option = -1

    except ValueError as e:
        print("Invalid input. Please enter a number between 0 and 6.")


print("\nSee you later!")
