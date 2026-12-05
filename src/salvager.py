import logging
logger = logging.getLogger(__name__)

VALID_LOCATIONS = ['docked', 'near', 'far']

HEALTH_UPGRADES = {0: 10, 
                   1: 20,
                   2: 30,
                   3: 40
                }

BATTERY_UPGRADES = {0: 10,
                    1: 15,
                    2: 20,
                    3: 25
                }

ATTACK_UPGRADES = {0: 3,
                   1: 6,
                   2: 9,
                   3: 12
                }

DEFENSE_UPGRADES = {0: 1,
                    1: 2,
                    2: 3,
                    3: 4
                }

CAPACITY_UPGRADES = {0: 10,
                     1: 15,
                     2: 20,
                     3: 25
                    }


class Salvager():

    def __init__(self):
        # Init with default stats
        self._health_upgrade_level = 0
        self.max_health = HEALTH_UPGRADES[self._health_upgrade_level]
        self.health = self.max_health
        self._battery_upgrade_level = 0
        self.max_battery = BATTERY_UPGRADES[self._battery_upgrade_level]
        self.battery = self.max_battery
        self._attack_upgrade_level = 0
        self.attack = ATTACK_UPGRADES[self._attack_upgrade_level]
        self._defense_upgrade_level = 0
        self.defense = DEFENSE_UPGRADES[self._defense_upgrade_level]
        self._capacity_upgrade_level = 0
        self.max_capacity = CAPACITY_UPGRADES[self._capacity_upgrade_level]
        self.current_capacity = 0
        self.inventory = {}
        self.critical_chance = 5 # /100

        self.location = 'docked'

    def move(self, location):
        '''Change location of Salvager'''
        if location not in VALID_LOCATIONS:
            raise Exception("Location {} is not valid.".format(location))
        self.location = location


    def recharge(self):
        '''Restore battery and health to max.'''
        self.health = HEALTH_UPGRADES[self._health_upgrade_level]
        self.battery = BATTERY_UPGRADES[self._battery_upgrade_level]


    def update_current_capacity(self):
        '''Calculate and update current amount in inventory'''
        curr_amount = 0
        for salvage_type in self.inventory.keys():
            curr_amount += self.inventory[salvage_type]

        if curr_amount > self.max_capacity:
            raise Exception('Cannot exceed Salvager Max Capacity.')
        
        self.current_capacity = curr_amount


    def add_to_inventory(self, type, amount) -> int:
        '''Add item to inventory and update the capacity'''

        # Limit amount picked up to salvager capacity
        if amount + self.current_capacity > self.max_capacity:
            amount = self.max_capacity - self.current_capacity

        if type in self.inventory.keys():
                self.inventory[type] = self.inventory[type] + amount
        else:
            self.inventory[type] = amount

        self.update_current_capacity()

        return amount
        

    def upgrade(self, stat_name, upgrade_num):
        if stat_name == 'health':
            if upgrade_num in HEALTH_UPGRADES.keys():
                self._health_upgrade_level = upgrade_num
                self.health = HEALTH_UPGRADES[self._health_upgrade_level]
            else:
                raise Exception("Upgrade number {} not valid.".format(upgrade_num))
        elif stat_name == 'battery':
            pass
        elif stat_name == 'attack':
            pass
        elif stat_name == 'defense':
            pass
        elif stat_name == 'capacity':
            pass
        else:
            raise Exception("Unknown stat: {}".format(stat_name))



    