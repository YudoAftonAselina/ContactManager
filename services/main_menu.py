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
