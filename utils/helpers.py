def ClearScreen():
    print("\033c", end="")

def BackToMain(IsValid):
    while True:
        validation = input(" Back to Main Menu? (y or n): ")

        if validation.lower() == "y":
            return IsValid

        elif validation.lower() == "n":
            IsValid = True
            return IsValid

        else:
            print(" Hmm, that doesn't look right. try again please.")
            time.sleep(3)
            ClearScreen()