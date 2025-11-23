from utils.alerts import *
from utils.helpers import *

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

                return name, phone_number, email, address, description

            else:
                AlertRequired()
                print("- Add a new contact ")
                print(f" Name: {name} ")

        else:
            AlertRequired()