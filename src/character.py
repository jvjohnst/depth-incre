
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
        self.metals = 0
        self.circuitry = 0
        self.plastics = 0
        self.organics = 0
        self.minerals = 0
