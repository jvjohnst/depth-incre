from src.salvager import Salvager

import pandas as pd

from random import randrange, choices, randint
import logging
logger = logging.getLogger(__name__)

'''
Modifiers are rare occurences that change the stats of the creatures, for better or worse.
'''
MODIFIER_CHANCE = 33 # Likeliness of a modifier being applied
MODIFIER_LIST = ['Weak','Savage','Sickly','Lively','Frail','Scaled','Gaunt','Bloated','Mutated']
MODIF_CHANCES = [ 13,    12,      13,      12,      10,     12,      13,     10,       5]


class SeaCreature():

    def __init__(self, all_sea_creatures_df: pd.DataFrame, salvager_location: str):
        '''Defines a Sea Creature encountered by the Salvager.
        
        :param all_sea_creatures_df: pd.DataFrame of all sea creatures available
        :param salvager_location: String name of location salvager is at.
        '''

        # Randomly select a Sea Creature based on where the Salvager is located
        logger.debug("Generating a sea creature for location {}".format(salvager_location))

        local_creatures_df = all_sea_creatures_df[all_sea_creatures_df['location'] == salvager_location]
        stats = local_creatures_df.iloc[[randint(0, len(local_creatures_df.index)-1)]].to_dict(orient='records')[0]
        self.name = stats['name']

        logger.debug("Selected sea creature: {}".format(self.name))


        # Determine if there's a modifier:
        self.modifier = None
        if randrange(0, 100, 1) < MODIFIER_CHANCE:

            self.modifier = choices(MODIFIER_LIST, MODIF_CHANCES)[0]
            logger.debug('Rolled the modifier: {}'.format(self.modifier))

        # Roll stats:
        # TODO: Implement a smarter algorithm for modifiers
        # Health
        if self.modifier == 'Sickly':
            self.health = stats['health_low']
        elif self.modifier == 'Lively':
            self.health = stats['health_high']
        else:
            self.health = randint(stats['health_low'], stats['health_high'])

        # Attack
        if self.modifier == 'Weak':
            self.attack = stats['attack_low']
        elif self.modifier == 'Savage':
            self.attack = stats['attack_high']
        else:
            self.attack = randint(stats['attack_low'], stats['attack_high'])

        # Defense
        if self.modifier == 'Frail':
            self.defense = stats['defense_low']
        elif self.modifier == 'Scaled':
            self.defense = stats['defense_high']
        else:
            self.defense = randint(stats['defense_low'], stats['defense_high'])

        # Drop
        if self.modifier == 'Gaunt':
            self.drop = stats['drop_low']
        elif self.modifier == 'Bloated':
            self.drop = stats['drop_high'] * 2
        else:
            self.drop = randint(stats['drop_low'], stats['drop_high'])

        # Mutated == max stats
        if self.modifier == 'Mutated':
            self.health == stats['health_high']
            self.attack = stats['attack_high']
            self.defense = stats['defense_high']
            self.drop = stats['drop_high'] * 2