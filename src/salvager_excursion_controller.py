from src.salvager import Salvager
from src.sea_creature import SeaCreature
from src.character import Character

import os
import pandas as pd
from random import randrange, randint, choices, choice

import src.helpers as helpers
import logging
logger = logging.getLogger(__name__)


SALVAGE_CHOICES = ['Metals', 'Circuitry', 'Plastics', 'Organics']
SALVAGE_CHANCES = [30,       10,          20,         40]


def salvage_event(salvager: Salvager, salvage_type = None, salvage_amount = None):
    '''Handles the logic for a salvage event'''

    salvager.update_current_capacity()
    logger.debug('Current capacity: {}'.format(salvager.current_capacity))

    # If not specified, determine type and amount of salvage found
    if not salvage_type:
        salvage_type = choices(SALVAGE_CHOICES, SALVAGE_CHANCES)[0]
    if not salvage_amount:
        salvage_amount = randint(1,4)

    if salvager.current_capacity == salvager.max_capacity:
        print('SALVAGER DETECTED {} BUT IS AT FULL CAPACITY.\n'.format(salvage_type.upper()))

    else:
        salvage_amount = salvager.add_to_inventory(salvage_type, salvage_amount)
        print('DETECTING {}. RECOVERED {} UNITS.\n'.format(salvage_type.upper(), salvage_amount))

    input("Enter to continue...")
    helpers.clear_console()

    return


def encounter_event(salvager: Salvager, all_sea_creatures_df: pd.DataFrame):
    '''Defines the logic for controlling a creature encounter while on a Salvaging excursion.
    
    :param salvager: Salvager in encounter
    :param all_sea_creatures_df: Pandas DataFrame with all of the Sea Creatures read in from a csv
    '''

    # Generate an appropriate Sea Creature for the encounter
    creature = SeaCreature(all_sea_creatures_df, salvager.location)
    curr_name = ' '.join(filter(None, (creature.modifier, creature.name)))
    print(f'HOSTILE ORGANISM IDENTIFIED: {curr_name.upper()}.\n\n')
    input("Enter to continue...")


    # Ask what player would like to do:
    action_choice = None
    while 1:
        helpers.clear_console()
        print(vars(creature))
        curr_name = ' '.join(filter(None, (creature.modifier, creature.name)))
        print(f'ENGAGING: {curr_name.upper()}.\n\n' \
            f'{creature.name.upper()} HEALTH: {creature.health}\n'
            '---------------------------\n'
            f'SALVAGER HEALTH: {salvager.health}/{salvager.max_health}\n\n'
            '1. Attack\n2. Flee\n')
        action_choice = input("> ")
        logger.debug('Player input: {}'.format(action_choice))
        print('')

        match action_choice:
            case '1':
                # Handle Salvager Attack

                # Check critical
                hit = None
                curr_attack = salvager.attack
                if choices([True, False], [salvager.critical_chance, 100-salvager.critical_chance])[0]:
                    hit = True
                    curr_attack *= 2
                else:
                    # Check miss:
                    hit = choices([True, False], [80,20])[0]
                    if hit:
                        # Add attack variance
                        curr_attack += randint(-2,2)
                    else:
                        print(choice(['SALVAGER ATTACK MISSED.', f'{creature.name.upper()} EVADED ATTACK.']))

                if hit:
                    curr_attack -= creature.defense

                    if curr_attack < 1:
                        print('SALVAGER ATTACK INEFFECTIVE.')
                    else:
                        print(f'SALVAGER ATTACK DEALT {curr_attack} DAMAGE.')
                        creature.health -= curr_attack

            case '2':
                # Attempt to flee
                if choices([True, False],[40,60])[0]:
                    helpers.clear_console()
                    print('SUCCESSFULLY DISENGAGED.\n')
                    input("Enter to continue...")
                    helpers.clear_console()
                    return
                else:
                    print('DISENGAGEMENT UNSUCCESSFUL.')
            case _:
                continue

        # Check for creature death
        if creature.health < 1:
            # Award Organics = creature's drop
            drop_amount = salvager.add_to_inventory('Organics', creature.drop)
            print(f'\n{creature.name.upper()} SLAIN.\nRECOVERED {drop_amount} ORGANICS FROM CARCASS.\n')
            input("Enter to continue...")
            helpers.clear_console()
            return 
        
        # Handle Creature attack
        # Check critical
        hit = None
        curr_attack = creature.attack
        if choices([True, False], [5, 100-5])[0]: # TODO: Could give creatures critical chances
            hit = True
            curr_attack *= 2
        else:
            # Check miss:
            hit = choices([True, False], [80,20])[0]
            if hit:
                # Add attack variance
                curr_attack += randint(-2,2)
            else:
                print(choice([f'{creature.name.upper()} ATTACK MISSES.\n', 'SUCCESSFULLY EVADED ATTACK.\n']))

        if hit:
            curr_attack -= salvager.defense

            # 1 minimum to Salvager
            if curr_attack < 1:
                curr_attack = 1 
            
            print(f'SUSTAINED {curr_attack} DAMAGE FROM {creature.name.upper()} STRIKE.\n')
            salvager.health -= curr_attack

        input("Enter to continue...")

        # Check for salvager death
        if salvager.health < 1:
            return
        

def special_event(salvager: Salvager):
    '''Defines various special events that can happen.'''

    EVENT_NAMES =   ['Current', 'Deposit', 'Leviathan']
    EVENT_CHANCES = [50,        40,         10]

    event = choices(EVENT_NAMES, EVENT_CHANCES)[0]
    match event:
        case 'Current':
            print('ALERT: ABNORMALLY STRONG CURRENT DETECTED.\nINITIATING STABILIZATION PROCEDURES.\n')
            # Possibly take damage
            damage = randint(0,5)
            if damage:
                salvager.health -= damage
                print(f'SUSTAINED {damage} COLLISION DAMAGE.')
            # Possibly lose battery
            battery = randint(2,4)
            if battery:
                salvager.battery -= battery
                print(f'MANUEVERS USED {battery} BATTERY.')

            input("Enter to continue...")
            helpers.clear_console()
            return 
        
        case 'Deposit':
            salvage_event(salvager, 'Minerals', randint(7, 15))
        
        case 'Leviathan':
            print('LARGE HOSTILE ENTITY DETECTED.\nINITIATING EVASIVE MANEUVERS.\n')
            input("Enter to continue...")
            helpers.clear_console()

            hit = choices([True, False], [60,40])[0]
            if hit:
                damage = randint(7,15) - salvager.defense
                if damage < 1:
                    damage = 1
                salvager.health -= damage
                print(f'SUSTAINED {damage} DAMAGE.\n')
            else:
                print('SUCCESSFULLY EVADED ATTACK.\n')
            
            input("Enter to continue...")
            helpers.clear_console()
            return 


def exploration_controller(salvager: Salvager, all_sea_creatures_df: pd.DataFrame):
    '''Defines loop for exploration'''

    helpers.clear_console()

    print(vars(salvager))

    while 1:
        
        # Check salvager conditions
        if salvager.health < 1:
            return 'dead'
        if salvager.battery < 1:
            return 'low_battery'

        # Ask what player would like to do:
        action_choice = None
        while 1:
            print(f'STATUS: STABLE\n' \
            f'LOCATION: {salvager.location.upper()}\n' \
            f'HEALTH: {salvager.health}/{salvager.max_health}\n' \
            f'BATTERY: {salvager.battery}/{salvager.max_battery}\n' \
            f'CAPACITY: {salvager.current_capacity}/{salvager.max_capacity}\n\n' \
            '1. Continue\n2. Return\n')
            action_choice = input("> ")
            logger.debug('Player input: {}'.format(action_choice))
            print('\n')

            match action_choice:
                case '1':
                    break
                case '2':
                    return 'exit'
                case _:
                    continue
        
        helpers.clear_console()

        # Determine event
        event = choices(['Encounter', 'Salvage', 'Nothing', 'Special'], 
                        [25,           25,        45,        5])[0]
        logger.debug('{} event rolled.'.format(event))

        match event:
            case 'Encounter':
                encounter_event(salvager, all_sea_creatures_df)

            case 'Salvage':
                salvage_event(salvager)

            case 'Nothing':
                print('QUANDRANT EXPLORED. NO ABNORMALITIES DETECTED.\n')

            case 'Special':
                special_event(salvager)

            case _:
                raise Exception(f'Unexpected event: {event}')

        # Decrement battery for each action taken
        salvager.battery -= 1
    

def salvager_excursion_controller(character: Character, salvager: Salvager):
    '''Defines the logic for controlling a Salvaging excursion.'''

    # Initiate a salvage session
    salvager.location = 'near'
    salvager.recharge()
    salvager.inventory = {}
    salvager.current_capacity = 0

    all_sea_creatures_df = pd.read_csv(os.path.join('resources','creature_stats.csv'), header=0)

    # Salvage Loop
    result = exploration_controller(salvager, all_sea_creatures_df)

    helpers.clear_console()

    salvager.location = 'docked'

    # Handle result
    match result:
        case 'death':
            print('DRONE DESTRUCTION IMMINENT.\nEMERGENCY CARGO EVACUATION.\nSALVAGER RETURNING TO DOCK...\n')
            input("Enter to continue...")
            return result
        case 'low_battery':
            print('LOW BATTERY THRESHOLD EXCEEDED.\nEMERGENCY CARGO EVACUATION.\nSALVAGER RETURNING TO DOCK...\n')
            input("Enter to continue...")
            return result
        case 'exit':
            print('SALVAGER RETURNING TO DOCK...\n')
            # Update character inventory
            for type in salvager.inventory.keys():
                match type:
                    case 'Metals':
                        print(f'UNLOADED {salvager.inventory[type]} {type}...')
                        character.metals += salvager.inventory[type]
                    case 'Circuitry':
                        print(f'UNLOADED {salvager.inventory[type]} {type}...')
                        character.circuitry += salvager.inventory[type]
                    case 'Plastics':
                        print(f'UNLOADED {salvager.inventory[type]} {type}...')
                        character.plastics += salvager.inventory[type]
                    case 'Organics':
                        print(f'UNLOADED {salvager.inventory[type]} {type}...')
                        character.organics += salvager.inventory[type]
                    case 'Minerals':
                        print(f'UNLOADED {salvager.inventory[type]} {type}...')
                        character.minerals += salvager.inventory[type]
                    case _:
                        print('Item {} not implemented'.format(type))
            input("\nEnter to continue...")
            return result