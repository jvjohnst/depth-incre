import sys
import os

def clear_console():
    '''OS agnostic function to clear console.'''
    #sys.stdout.write("\033[H")
    os.system('cls' if os.name == 'nt' else 'clear')
    print('\n\n====================================================')

