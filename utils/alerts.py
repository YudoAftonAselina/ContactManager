import time
from utils.helpers import *

def AlertRequired():
    print(" I think, you forgot to type something in this field.")
    time.sleep(3)
    ClearScreen()

def AlertValueError():
    print(" Hmm, that doesn't look right. try again please.")
    time.sleep(3)
    ClearScreen()