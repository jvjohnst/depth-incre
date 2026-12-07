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





def render_control_display():
    '''Render all currently available controls'''
    pass


class Game():

    def __init__(self):

        pygame.init()
        self.screen = pygame.display.set_mode((1000,700))
        self.clock = pygame.time.Clock()

        self.current_game_screen = 'Capsule'
        self.running = True
    
        self.default_font = pygame.font.Font(os.path.join('resources', 'FORCED SQUARE.ttf'), 32)
    
        # Initialize Game Objects
        self.salvager = Salvager()
        self.character = Character()
    
        self.text_wall = TextWall()
        self.button = Button(
            self.screen, 75, 375, 400, 50, text='Launch Salvager',
            font=self.default_font, margin=20,
            inactiveColour='seashell3',
            pressedColour='seashell2', radius=5,
            onRelease=lambda: print('Click')
        )
        
        self.button_2 = Button(
            self.screen, 75, 450, 400, 50, text='Add Minerals',
            font=self.default_font, margin=20,
            inactiveColour='seashell3',
            pressedColour='seashell2', radius=5,
            onRelease=lambda: self.increment_minerals()
        )

    def increment_minerals(self):
        self.character.resources['Minerals'] += 1

    def increment_items(self):
        '''Add a specified amount of resources to the character's supply'''
        self.character.resources['Metals'] += 1
        self.character.resources['Organics'] += 2
        self.character.resources['Plastics'] += 10


    def render_resources(self, resources_dict: dict):
        '''Render all resource amounts to appropriate area'''

        i = 0
        for type in resources_dict.keys():
            
            if resources_dict[type] > 0:
                
                # Render the obj
                text_surface = self.default_font.render(f'{type}: {resources_dict[type]}', True, 'Black')
                text_rect = text_surface.get_rect(topleft=(525, 375+i*(32+10)))
                self.screen.blit(text_surface, text_rect)
                i += 1

    def loop(self):
        dt = 0
        time_elapsed_since_last_action = 0

        while self.running:
    
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False
    
            time_elapsed_since_last_action += dt
            if time_elapsed_since_last_action > 1000:
                self.increment_items()
                time_elapsed_since_last_action = 0 # reset it to 0 so you can count again        
    
            # Render the screen elements
            self.screen.fill("royalblue4")
            self.screen.blit(base_layer, (25,25))
            self.screen.blit(information_display, (50,50))
            self.screen.blit(input_area, (50,350))
            self.screen.blit(resource_area,(500,350))
    
            # Render text on screen
            self.text_wall.parse_text("You sit at the controls for the Salvager Drone.")
            self.text_wall.draw()   
            self.render_resources(self.character.resources)
    
            # Handle player input
    
            self.button.listen(events)
            self.button.draw()
            self.button_2.listen(events)
            self.button_2.draw()
    
            keys = pygame.key.get_pressed()
            
            if keys[pygame.K_q]:
                self.running = False
    
            pygame_widgets.update(events)
            pygame.display.flip()
    
            dt = self.clock.tick(60) #/ 1000 # limits FPS to 60


if __name__ == "__main__":

    
    game = Game()
    game.loop()

    pygame.quit()

    

    # button = Button(screen, 100, 100, 300, 150, text='Click Me', onClick=lambda: print('click'))

    # textbox = TextBox(screen, 100, 100, 800, 80, fontSize=50,
    #                   borderColour=(255, 0, 0), textColour=(0, 200, 0),
    #                 radius=10, borderThickness=5, placeholderText=f'Metals: {metals}')

    # test_surface = pygame.Surface((200,100))
    # test_surface.fill('Blue')



   