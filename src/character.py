
import logging
logger = logging.getLogger(__name__)

BILGE_TOOLS = {0: {'name': 'hands', 'amount': 1},
               1: {'name': 'cup', 'amount': 3},
               2: {'name': 'bucket', 'amount': 5},
               3: {'name': 'vacsac', 'amount': 10}
               }

class Character():

    def __init__(self):
        '''Create basic starting character'''
        self._bilge_upgrade_level = 0

        # Resource amounts
        self.resources = {
                    'Metals': 0,
                    'Minerals': 0,
                    'Circuitry': 0,
                    'Plastics': 0,
                    'Organics': 0
                          }

