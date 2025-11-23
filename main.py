from utils.helpers import *
from utils.alerts import *

# Create Function
def Create():
    while True:
        print("- Add a new contact ")
        name = input(" Name: ")

        if name:
            phone_number = input(" Phone Number: ")

            if phone_number:
                email = input(" Email Address (optional): ")
                address = input(" Address (optional): ")
                description = input(" Description (optional): ")

            else:
                AlertRequired()
                print("- Add a new contact ")
                print(f" Name: {name} ")

        else:
            AlertRequired()

# Main Menu Function
def MainMenu():
    print("===================")
    print("  Contact Manager  ")
    print("===================")
    print(" 1. Add New        ")
    print(" 2. Show List      ")
    print(" 3. Update Contact ")
    print(" 4. Delete Contact ")
    print(" 5. Search Contact ")
    print("===================")
    choice = int(input(" Select (1 - 6): "))

    try:
        if choice > 0 and choice < 7:
            return choice

        else:
            print(" Alert: Insert the right choice! ")

    except ValueError:
        AlertValueError()

# Main Loop
while True:

    # Main Menu
    choice = MainMenu()

    match choice:
        case 1:
            ClearScreen()
            break

        case 2:
            break