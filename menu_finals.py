import os

owner = "Neill Gerald C. De Rosas"
section = "BSIT-1B"
subject = "ITCS102"

menu_defs = {
    "A": "Runnable lab exercises from Activity 1 to Activity 25.",
    "L": "Topic definitions and short syntax examples.",
    "Q": "Practice problems like patterns, change breakdown, and fees.",
    "M": "Basic print, math, shapes, and note pad without external code execution.",
}

lessons = {
    "1": ("Print", "Outputs text or values to the screen.", 'print("Hello BSIT-1B")'),
    "2": ("Escape Sequence", "Uses backslash codes like \\n for new line and \\t for tab.", 'print("Line 1\\n\\tLine 2")'),
    "3": ("Operators", "Performs math (+, -, *, //, %) and comparisons (==, !=, <, >).", "print(14 // 4, 14 % 4)"),
    "4": ("If Statements", "Runs code only when a condition is true.", 'grade = 90\nif grade >= 75:\n    print("Pass")'),
    "5": ("Loops", "Repeats actions with for or while.", "for i in range(1, 4):\n    print(i)"),
    "6": ("Lists", "Ordered list of items inside square brackets.", 'heroes = ["Spider-Man", "Iron Man"]\nprint(heroes[0])'),
    "7": ("Dictionaries", "Stores key and value pairs.", 'hero = {"name": "Peter Parker", "alias": "Spider-Man"}\nprint(hero["alias"])'),
    "8": ("Functions", "Reusable block of code made with def.", "def hi(n):\n    return 'Hi ' + n\nprint(hi('Neill'))"),
}

activity_titles = {
    "1": "Name & Section Printer",
    "2": "Hello World Output",
    "3": "Variables & Data Types",
    "4": "Quotes, Tabs & Newlines",
    "5": "Basic Arithmetic",
    "6": "Input + 10",
    "7": "Running Total Updates",
    "8": "Hobbies String Join",
    "9": "Comparison Operators",
    "10": "Simple Login Check",
    "11": "Age Group Classifier",
    "12": "Star Triangle",
    "13": "MCU Roster Append",
    "14": "Add Two Function",
    "15": "Nested Number Rows",
    "16": "Spaced Star Triangle",
    "17": "Avengers List Edits",
    "18": "Continue Loop",
    "19": "Login Attempt Counter",
    "20": "MCU Character Collector",
    "21": "Hero Route & Fare Sim",
    "22": "MCU Team Dictionary",
    "23": "Factorial Calculator",
    "24": "Mini Utility Menu",
    "25": "Nested MCU Database",
}

activity_defs = {
    "1": "Prints your name and section repeatedly.",
    "2": "Displays a basic Hello, World! message.",
    "3": "Stores and prints variables of different types.",
    "4": "Demonstrates quotes, tabs, and newlines.",
    "5": "Runs arithmetic operations on two numbers.",
    "6": "Reads user input and adds 10.",
    "7": "Updates a running total with += and -=.",
    "8": "Joins text inputs into a hobbies string.",
    "9": "Compares two values using relational operators.",
    "10": "Checks a registered username and password.",
    "11": "Classifies age into kid, teen, or adult.",
    "12": "Prints a growing asterisk triangle.",
    "13": "Appends an MCU hero to a list.",
    "14": "Defines a function that adds two numbers.",
    "15": "Uses nested loops to print number rows.",
    "16": "Prints spaced stars using nested loops.",
    "17": "Modifies an Avengers list with append, insert, and remove.",
    "18": "Loops until the user stops.",
    "19": "Counts failed login attempts in a while loop.",
    "20": "Collects MCU character names in a list.",
    "21": "Simulates boarding, drop-offs, and reversing stops.",
    "22": "Groups MCU heroes by team in a dictionary.",
    "23": "Computes the factorial of a number.",
    "24": "Runs a mini menu for greeting and squaring.",
    "25": "Displays nested MCU groups, teams, and powers.",
}

challenge_defs = {
    "1": "Builds an asterisk pyramid with a greeting.",
    "2": "Breaks a peso amount into bills and coins.",
    "3": "Estimates shipping cost from weight and distance.",
    "4": "Computes a loan total with 5% interest.",
    "5": "Prints inverted stars and numbered rows.",
    "6": "Draws an X pattern using row and column checks.",
    "7": "Prints Floyd's triangle of counting numbers.",
    "8": "Prints a symmetric diamond pattern.",
    "9": "Prints a monthly loan payment schedule.",
}

scratch_notes = []
completed = 0


def clear():
    os.system("cls" if os.name == "nt" else "clear")


#ACTIVITIES (1 - 25)

def act_1():
    for _ in range(3):
        print(owner)
    print(section)


def act_2():
    print("Hello, World!")


def act_3():
    name = owner
    age = 19
    height_cm = 155
    is_student = True
    print(name, age, height_cm, is_student)


def act_4():
    print('Quote: "Python"\tTab\nNew line')


def act_5():
    a = 8
    b = 6
    print("Add:", a + b)
    print("Sub:", a - b)
    print("Mul:", a * b)
    print("Div:", a / b)
    print("Floor:", a // b)
    print("Mod:", a % b)


def act_6():
    n = int(input("Enter a number: "))
    print("Plus 10:", n + 10)


def act_7():
    total = 10
    total += int(input("Add: "))
    total -= int(input("Subtract: "))
    print("Total:", total)


def act_8():
    h1 = input("Hobby 1: ")
    h2 = input("Hobby 2: ")
    hobbies = h1 + ", " + h2
    print("Hobbies:", hobbies)


def act_9():
    x = int(input("x: "))
    y = int(input("y: "))
    print("x == y:", x == y)
    print("x > y:", x > y)
    print("x < y:", x < y)


def act_10():
    user = input("Create username: ")
    pw = input("Create password: ")
    if input("Login user: ") == user and input("Login pass: ") == pw:
        print("Access granted.")
    else:
        print("Access denied.")


def act_11():
    age = int(input("Age: "))
    if age < 13:
        print("Kid")
    elif age < 20:
        print("Teen")
    else:
        print("Adult")


def act_12():
    for i in range(1, 6):
        print("*" * i)


def act_13():
    heroes = ["Spider-Man", "Captain America", "Thor"]
    heroes.append(input("Add an MCU hero: "))
    print("Roster:", heroes)


def act_14():
    def add_two(a, b):
        return a + b
    x = int(input("First: "))
    y = int(input("Second: "))
    print("Sum:", add_two(x, y))


def act_15():
    for _ in range(3):
        for n in range(1, 6):
            print(n, end=" ")
        print()


def act_16():
    for x in range(1, 6):
        for y in range(1, x + 1):
            print("*", end=" ")
        print()


def act_17():
    avengers = ["IRON MAN", "THOR", "HULK", "HAWKEYE"]
    avengers.append("BLACK WIDOW")
    avengers.insert(1, "CAPTAIN AMERICA")
    avengers.remove("HAWKEYE")
    print(avengers)


def act_18():
    while True:
        ans = input("Continue? (yes/no): ").strip().lower()
        if ans == "yes":
            print("Continuing...")
        else:
            break


def act_19():
    tries = 0
    while True:
        user = input("Username: ")
        pw = input("Password: ")
        if user == "neill" and pw == "1234":
            print("Login OK. Failed tries:", tries)
            break
        tries += 1
        print("Try again.")


def act_20():
    mcu_heroes = []
    ask = input("Add an MCU character? (yes/no): ").strip().lower()
    while ask == "yes":
        mcu_heroes.append(input("Character name: "))
        ask = input("Add another? (yes/no): ").strip().lower()
    print(mcu_heroes)


def act_21():
    stops = ["Avengers HQ", "Queens", "Wakanda", "Sanctum"]
    passengers = []
    fare = 0
    while True:
        print("Passengers:", passengers, "| Fare:", fare)
        c = input("[1] Board  [2] Drop off  [3] Reverse route  [0] Stop: ").strip()
        if c == "1":
            passengers.append(input("Hero name: "))
            fare += 14
        elif c == "2" and passengers:
            print("Off:", passengers.pop(0))
        elif c == "3":
            stops.reverse()
            print("Route:", stops)
        elif c == "0":
            break


def act_22():
    mcu_roster = {
        "Avengers": ["Iron Man", "Captain America", "Thor"],
        "Guardians": ["Star-Lord", "Rocket", "Groot"],
        "Spider-Verse": ["Peter Parker", "Miles Morales"],
    }
    for team, members in mcu_roster.items():
        print(team, "->", members)


def act_23():
    n = int(input("Factorial of: "))
    ans = 1
    for i in range(1, n + 1):
        ans *= i
    print("Result:", ans)


def act_24():
    while True:
        c = input("[1] Say hi  [2] Square a number  [0] Back: ").strip()
        if c == "1":
            print("Hi", input("Name: "))
        elif c == "2":
            x = int(input("Number: "))
            print("Square:", x * x)
        elif c == "0":
            break


def act_25():
    mcu_db = {
        "Earth Heroes": {
            "Avengers": {"Peter Parker": "Spider-Sense & Web-Shooters"},
            "Wakanda": {"Shuri": "Vibranium Tech"},
        },
        "Cosmic": {
            "Guardians": {"Nebula": "Cybernetic Combat"},
        },
    }
    for group, teams in mcu_db.items():
        print(group)
        for team, heroes in teams.items():
            print(" ", team, heroes)


activities = {
    "1": act_1, "2": act_2, "3": act_3, "4": act_4, "5": act_5,
    "6": act_6, "7": act_7, "8": act_8, "9": act_9, "10": act_10,
    "11": act_11, "12": act_12, "13": act_13, "14": act_14, "15": act_15,
    "16": act_16, "17": act_17, "18": act_18, "19": act_19, "20": act_20,
    "21": act_21, "22": act_22, "23": act_23, "24": act_24, "25": act_25,
}


#CODE CHALLENGES (1 - 9)

def cc_1():
    rows = int(input("Pyramid rows: "))
    for i in range(1, rows + 1):
        print(" " * (rows - i) + "* " * i)
    print("Hi, " + owner + " (" + section + ")")


def cc_2():
    peso = int(input("Amount in pesos: "))
    for bill in [1000, 500, 200, 100, 50, 20, 10, 5, 1]:
        print(bill, "->", peso // bill)
        peso = peso % bill


def cc_3():
    kg = float(input("Weight (kg): "))
    km = float(input("Distance (km): "))
    fee = (kg * 2.5) + (km * 0.15)
    print("Shipping fee:", round(fee, 2))


def cc_4():
    loan = float(input("Loan amount: "))
    rate = 0.05
    print("Total with 5% interest:", round(loan * (1 + rate), 2))


def cc_5():
    for x in range(5, 0, -1):
        print("* " * x)
    print()
    for a in range(1, 6):
        print((str(a) + " ") * a)


def cc_6():
    n = int(input("Rows for X: "))
    for r in range(n):
        line = ""
        for c in range(n):
            if r == c or r + c == n - 1:
                line += "*"
            else:
                line += " "
        print(line)


def cc_7():
    rows = int(input("Rows for Floyd triangle: "))
    num = 1
    for i in range(1, rows + 1):
        for _ in range(i):
            print(num, end=" ")
            num += 1
        print()


def cc_8():
    rows = int(input("Diamond half-height: "))
    for i in range(rows):
        print(" " * (rows - i - 1) + "* " * (i + 1))
    for i in range(rows - 2, -1, -1):
        print(" " * (rows - i - 1) + "* " * (i + 1))


def cc_9():
    loan = 1000.0
    years = 2
    rate = 0.00256
    months = years * 12
    principal = loan / months
    rem = loan
    for m in range(1, months + 1):
        interest = rem * rate
        rem -= principal
        print(f"Month {m:02d}: payment=${principal + interest:.2f} | remaining=${max(rem, 0):.2f}")


challenges = {
    "1": cc_1, "2": cc_2, "3": cc_3, "4": cc_4, "5": cc_5,
    "6": cc_6, "7": cc_7, "8": cc_8, "9": cc_9,
}


# MENUS & CODE PAD

def create_shapes():
    while True:
        clear()
        print("=== CREATE SHAPES ===")
        print("[1] Right Triangle")
        print("[2] Square")
        print("[3] Pyramid")
        print("[4] X Pattern")
        print("[0] Back")
        shape = input("--> ").strip()
        if shape == "0":
            break
        if shape not in {"1", "2", "3", "4"}:
            print("Invalid shape.")
            input("Enter to continue...")
            continue

        size = int(input("Size / rows: "))
        symbol = input("Character (default *): ").strip() or "*"
        print()

        if shape == "1":
            for i in range(1, size + 1):
                print(symbol * i)
        elif shape == "2":
            for _ in range(size):
                print((symbol + " ") * size)
        elif shape == "3":
            for i in range(1, size + 1):
                print(" " * (size - i) + (symbol + " ") * i)
        elif shape == "4":
            for r in range(size):
                line = ""
                for c in range(size):
                    if r == c or r + c == size - 1:
                        line += symbol
                    else:
                        line += " "
                print(line)

        input("\nEnter to continue...")


def code_pad():
    while True:
        clear()
        print("=== NEILL'S SIMPLE CODE PAD ===")
        print("[1] Quick Print Test   - Echoes text back to the screen.")
        print("[2] Quick Math Test    - Calculates +, -, *, or / on two numbers.")
        print("[3] Save a Code Line   - Stores a snippet or note in memory.")
        print("[4] View Saved Lines   - Lists saved lines from this session.")
        print("[5] Create Shapes      - Draws triangles, squares, pyramids, or X patterns.")
        print("[0] Back")
        pick = input("--> ").strip()

        if pick == "1":
            text = input("Type what to print: ")
            print("OUTPUT:", text)
            input("Enter to continue...")
        elif pick == "2":
            a = float(input("Number A: "))
            op = input("Operator (+, -, *, /): ").strip()
            b = float(input("Number B: "))
            if op == "+":
                print("Result:", a + b)
            elif op == "-":
                print("Result:", a - b)
            elif op == "*":
                print("Result:", a * b)
            elif op == "/":
                print("Result:", a / b if b != 0 else "Cannot divide by zero")
            else:
                print("Unknown operator")
            input("Enter to continue...")
        elif pick == "3":
            line = input("Write a line to save: ")
            scratch_notes.append(line)
            print("Saved.")
            input("Enter to continue...")
        elif pick == "4":
            for i, line in enumerate(scratch_notes, 1):
                print(f"{i}. {line}")
            input("Enter to continue...")
        elif pick == "5":
            create_shapes()
        elif pick == "0":
            break


def lessons_hub():
    global completed
    while True:
        clear()
        print("=== LESSONS ===")
        for k, (title, desc, _) in lessons.items():
            print(f"[{k}] {title} - {desc}")
        print("[0] Back")
        pick = input("--> ").strip()
        if pick == "0":
            break
        if pick in lessons:
            title, desc, ex = lessons[pick]
            print("\nTopic:", title)
            print("Definition:", desc)
            print("Example:\n" + ex)
            completed += 1
            input("Enter to continue...")


def activities_hub():
    global completed
    while True:
        clear()
        print("=== ACTIVITIES (1 - 25) ===")
        for k in sorted(activities.keys(), key=int):
            print(f"[{k}] {activity_titles[k]} - {activity_defs[k]}")
        print("[0] Back")
        pick = input("--> ").strip()
        if pick == "0":
            break
        if pick in activities:
            print()
            activities[pick]()
            completed += 1
            input("Enter to continue...")


def challenges_hub():
    global completed
    while True:
        clear()
        print("=== CODE CHALLENGES (1 - 9) ===")
        for k in sorted(challenges.keys(), key=int):
            print(f"[{k}] Challenge {k} - {challenge_defs[k]}")
        print("[0] Back")
        pick = input("--> ").strip()
        if pick == "0":
            break
        if pick in challenges:
            print()
            challenges[pick]()
            completed += 1
            input("Enter to continue...")


def main():
    print(f"FINALS MENU for {subject} ({section}).")
    visitor = input("Your name --> ").strip() or "Classmate"

    while True:
        clear()
        print(f"Hi {visitor}! {subject} Final Project by {owner} ({section})")
        print(f"Items checked this run: {completed}")
        print("-------------------------------------------------------")
        print(f"[A] Activities       - {menu_defs['A']}")
        print(f"[L] Lessons          - {menu_defs['L']}")
        print(f"[Q] Code Challenges  - {menu_defs['Q']}")
        print(f"[M] My Code Pad      - {menu_defs['M']}")
        print("[X] Exit")
        print("-------------------------------------------------------")
        choice = input("--> ").strip().upper()

        if choice == "A":
            activities_hub()
        elif choice == "L":
            lessons_hub()
        elif choice == "Q":
            challenges_hub()
        elif choice == "M":
            code_pad()
        elif choice == "X":
            break


if __name__ == "__main__":
    main()