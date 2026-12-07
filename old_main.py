import src.helpers as helpers
from src.character import Character
from src.salvager import Salvager
from src.salvager_excursion_controller import salvager_excursion_controller

import sys
import pygame
import logging
import time
logger = logging.getLogger(__name__)


def increment_items():
    character.metals += 1


if __name__ == "__main__":

    # Setup
    salvager = Salvager()
    character = Character()

    # Ask what player would like to do:
    action_choice = None
    helpers.clear_console()

    pygame.init()
    ACTION = pygame.event.custom_type() # our custom event that contains an action
    game_running = True
    clock = pygame.time.Clock()
    dt = 0
    x = 0
    time_elapsed_since_last_action = 0
    pygame.time.set_timer(pygame.event.Event(ACTION, action=increment_items()), 1000)
    while game_running:
        
        if x > 19:
            game_running = False

        for event in pygame.event.get():
            # if event is of type quit then set
            # running bool to false
            if event.type == pygame.QUIT:
                game_running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    game_running = False


        time_elapsed_since_last_action += dt
        # dt is measured in milliseconds, therefore 250 ms = 0.25 seconds
        if time_elapsed_since_last_action > 1000:
            increment_items()
            time_elapsed_since_last_action = 0 # reset it to 0 so you can count again
            x += 1
            print(f'Metals: {character.metals}')

        
        dt = clock.tick(60)

    pygame.quit()
    sys.exit()

    while 1:
        print('You sit at the controls for the Salvager drone.\n\n' \
            f'Inventory:\n' \
            f'Metals: {character.metals}\n' \
            f'Circuitry: {character.circuitry}\n' \
            f'Plastics: {character.plastics}\n' \
            f'Organics: {character.organics}\n' \
            f'Minerals: {character.minerals}\n\n' \

        '1. Deploy Salvager\n2. Exit\n')
        action_choice = input("> ")
        logger.debug('Player input: {}'.format(action_choice))

        match action_choice:
            case '1':
                result = salvager_excursion_controller(character, salvager)
            case '2':
                sys.exit()
            case _:
                helpers.clear_console()
                continue

        helpers.clear_console()

        match result:
            case 'death':
                print('The Salvager barely makes it back, but is able to be repaired.\n')
            case 'low_battery':
                print('The Salvager charges back to full battery.\n')
            case 'exit':
                pass