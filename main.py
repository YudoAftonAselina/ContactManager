from utils.helpers import *
from utils.alerts import *
from services.create import Create
from services.main_menu import MainMenu

contact_list = []
IsValid = False

# Main Loop
while not IsValid:

    # Main Menu
    choice = MainMenu()
    ClearScreen()

    match choice:
        case 1:
            Create()
            IsValid = BackToMain(IsValid)
            ClearScreen()

        case 2:
            break