# ===== DATA: same nested dictionary structure, Marvel edition =====
iron_man = ["Genius billionaire philanthropist", "Powered armor suit & repulsors"]
captain_america = ["Super-soldier from WWII", "Vibranium shield & tactical mastery"]
thor = ["God of Thunder from Asgard", "Mjolnir & lightning manipulation"]
spider_man = ["Friendly neighborhood hero from Queens", "Wall-crawling & spider-sense"]
doctor_strange = ["Sorcerer Supreme", "Mystic arts & Eye of Agamotto"]
scarlet_witch = ["Nexus being and Avenger", "Chaos magic & telekinesis"]
wolverine = ["Mutant with adamantium claws", "Healing factor & heightened senses"]
cyclops = ["Field leader of the X-Men", "Optic blasts"]
star_lord = ["Leader of the Guardians of the Galaxy", "Element Gun & jet boots"]

avengers_roster = {
    "Iron Man": iron_man,
    "Captain America": captain_america,
    "Thor": thor,
}
solo_heroes = {
    "Spider-Man": spider_man,
    "Doctor Strange": doctor_strange,
    "Scarlet Witch": scarlet_witch,
}
x_men_roster = {
    "Wolverine": wolverine,
    "Cyclops": cyclops,
}
guardians_roster = {
    "Star-Lord": star_lord,
}

earth_heroes = {"Avengers": avengers_roster, "Solo Heroes": solo_heroes}
cosmic_and_mutants = {"X-Men": x_men_roster, "Guardians": guardians_roster}

marvel = {"Earth's Mightiest": earth_heroes, "Beyond Earth": cosmic_and_mutants}


# ===== FUNCTIONS: each one does ONE job =====

def choose(dictionary, label, allow_new=False):
    """Show the keys as a numbered menu and return the one the user picks.
    If allow_new is True, option 0 lets the user make a new one."""
    options = []
    for key in dictionary:
        options.append(key)
    if allow_new:
        print("  0 - (new " + label + ")")
    for i in range(len(options)):
        print(" ", i + 1, "-", options[i])

    while True:
        try:
            number = int(input("Enter the " + label + " number: "))
        except ValueError:
            print("Numbers only.")
            continue
        if allow_new and number == 0:
            new_key = input("Name of the new " + label + ": ")
            dictionary[new_key] = {}           # make an empty dictionary for it
            return new_key
        if number >= 1 and number <= len(options):
            return options[number - 1]
        print("No such number. Try again.")


def show_hero(name, info):
    """Print one hero's name, bio and ability."""
    print("    " + name)
    print("      Bio:", info[0])
    print("      Ability:", info[1])


def visit_team():
    """Let the user pick a division, then a team/group, then a hero."""
    print("Which division?")
    division = choose(marvel, "division")
    print("Which group in", division + "?")
    group = choose(marvel[division], "group")
    heroes = marvel[division][group]
    print("Welcome to", group, "- heroes here:")
    for name in heroes:
        print("  *", name)
    print("Who do you want to meet?")
    name = choose(heroes, "hero")
    show_hero(name, heroes[name])


def show_all():
    """Print every division, group and hero."""
    for division, groups in marvel.items():
        print(division)
        for group, heroes in groups.items():
            print("  " + group)
            for name, info in heroes.items():
                show_hero(name, info)


def count_heroes():
    """Return how many heroes there are in total."""
    count = 0
    for groups in marvel.values():
        for heroes in groups.values():
            count = count + len(heroes)
    return count


def search_hero(query):
    """Print where a hero belongs, or 'not found'."""
    found = False
    for division, groups in marvel.items():
        for group, heroes in groups.items():
            if query in heroes:
                print(query, "is in", group, "(" + division + ")")
                show_hero(query, heroes[query])
                found = True
    if found == False:
        print(query, "not found.")


def add_hero():
    """Ask where the hero belongs, then store it in the right place."""
    print("Where does the hero belong?")
    division = choose(marvel, "division", allow_new=True)
    print("Which group in", division + "?")
    group = choose(marvel[division], "group", allow_new=True)
    name = input("Hero name: ")
    bio = input("Bio: ")
    ability = input("Ability: ")
    marvel[division][group][name] = [bio, ability]
    print(name, "was saved in", division, ">", group)


# ===== MAIN PROGRAM: the while loop just CALLS the functions =====
while True:
    print()
    print("===== MARVEL DATABASE =====")
    print("1. Visit a group")
    print("2. Show everything")
    print("3. Search a hero")
    print("4. Add a hero")
    print("5. Count heroes")
    print("6. Exit")
    choice = input("Choice: ")

    if choice == "1":
        visit_team()
    elif choice == "2":
        show_all()
    elif choice == "3":
        name = input("Hero name: ")
        search_hero(name)
    elif choice == "4":
        add_hero()
    elif choice == "5":
        print("Total heroes:", count_heroes())
    elif choice == "6":
        print("Avengers assemble—signing off!")
        break
    else:
        print("Invalid choice. Enter 1 to 6.")