import os
import pygame
import pygame_widgets
from pygame_widgets.button import Button


from src.screens.game_screen import GameScreen
from depth_incre import Game

# Color definitions: https://www.pygame.org/docs/ref/color_list.html
base_layer = pygame.Surface((950, 650))
base_layer.fill('seashell4')
information_display = pygame.Surface((900, 275))
information_display.fill('skyblue4')
input_area = pygame.Surface((450, 300))
input_area.fill('skyblue3')
resource_area = pygame.Surface((450, 300))
resource_area.fill('skyblue1')


class MainCapsule(GameScreen):
    '''This is the starting capsule of the game.'''

    def __init__(self, game: Game):
        ''''''
        super().__init__(game)

        self.time_elapsed_since_last_action = 0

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
        self.game.character.resources['Minerals'] += 1


    def increment_items(self):
        '''Add a specified amount of resources to the character's supply'''
        self.game.character.resources['Metals'] += 1
        self.game.character.resources['Organics'] += 2
        self.game.character.resources['Plastics'] += 10


    def render_resources(self, resources_dict: dict):
        '''Render all resource amounts to appropriate area'''

        i = 0
        for type in resources_dict.keys():
            
            if resources_dict[type] > 0:
                
                # Render the obj
                text_surface = self.game.default_font.render(f'{type}: {resources_dict[type]}', True, 'Black')
                text_rect = text_surface.get_rect(topleft=(525, 375+i*(32+10)))
                self.game.display.blit(text_surface, text_rect)
                i += 1


    def render_screen(self):
        # Render the screen elements
        self.game.display.fill("royalblue4")
        self.game.display.blit(base_layer, (25,25))
        self.game.display.blit(information_display, (50,50))
        self.game.display.blit(input_area, (50,350))
        self.game.display.blit(resource_area,(500,350))

        self.text_wall.parse_text("You sit at the controls for the Salvager Drone.")
        self.text_wall.draw()   

        self.render_resources(self.character.resources)

        self.button.draw()
        self.button_2.draw()



    def update(self, **kwargs):

        self.time_elapsed_since_last_action += kwargs['dt']
        if self.time_elapsed_since_last_action > 1000:
            self.increment_items()
            self.time_elapsed_since_last_action = 0 # reset it to 0 so you can count again

        # Handle player input
        self.button.listen(kwargs['events'])
        self.button_2.listen(kwargs['events'])

