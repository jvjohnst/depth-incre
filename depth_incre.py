import os
import pygame
import pygame_widgets
from pygame_widgets.button import Button

import src.helpers as helpers
from src.character import Character
from src.salvager import Salvager
from src.text_output import TextWall
from src.salvager_excursion_controller import salvager_excursion_controller


import sys
import pygame
import logging
import time
logger = logging.getLogger(__name__)


# Color definitions: https://www.pygame.org/docs/ref/color_list.html
base_layer = pygame.Surface((950, 650))
base_layer.fill('seashell4')
information_display = pygame.Surface((900, 275))
information_display.fill('skyblue4')
input_area = pygame.Surface((450, 300))
input_area.fill('skyblue3')
resource_area = pygame.Surface((450, 300))
resource_area.fill('skyblue1')


class Game():

    def __init__(self):

        pygame.init()

        self.display = pygame.display.set_mode((1000,700))

        self.clock = pygame.time.Clock()

        self.running = True
    
        self.default_font = pygame.font.Font(os.path.join('resources', 'FORCED SQUARE.ttf'), 32)
    
        # Initialize Game Objects
        self.salvager = Salvager()
        self.character = Character()
    
        self.text_wall = TextWall()

        from src.screens.main_menu import MainMenu
        main_menu_screen = MainMenu(self)
        
        self.current_game_screen = main_menu_screen


    def loop(self):
        dt = 0

        while self.running:
    
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False

            # Update and Render the game logic
            self.current_game_screen.update(dt=dt, events=events)
            self.current_game_screen.render_screen()
    
            keys = pygame.key.get_pressed()
            
            if keys[pygame.K_q]:
                self.running = False
    
            pygame_widgets.update(events)
            pygame.display.flip()
    
            dt = self.clock.tick(60) # limits FPS to 60


if __name__ == "__main__":

    game = Game()
    game.loop()

    pygame.quit()
