import os
import pygame
import pygame_widgets
from pygame_widgets.button import Button
from depth_incre import Game

from src.screens.game_screen import GameScreen


class MainMenu(GameScreen):
    '''Display the Main Menu screen on startup.'''

    def __init__(self, game: Game):
        super().__init__(game)

        title_font = pygame.font.Font(os.path.join('resources', 'FORCED SQUARE.ttf'), 100)a

        self.title_surf = title_font.render('Depth Incre', True, 'skyblue2')
        self.title_rect = self.title_surf.get_rect(midtop=(500,100))

        # Setup buttons
        self.button = Button(
            self.game.display, 200, 400, 600, 50, text='Start',
            font=self.game.default_font, margin=20,
            inactiveColour='seashell3',
            pressedColour='seashell2', radius=5,
            onRelease=lambda: print('Begin')
        )
        
        self.button_2 = Button(
            self.game.display, 200, 500, 600, 50, text='Quit',
            font=self.game.default_font, margin=20,
            inactiveColour='seashell3',
            pressedColour='seashell2', radius=5,
            onRelease=lambda: print('Quit')
        )


    def render_screen(self):
        '''Render the screen elements'''
        self.game.display.fill("royalblue4")
        self.game.display.blit(self.title_surf, self.title_rect)

        self.button.draw()
        self.button_2.draw()

        
    def update(self, **kwargs):
        '''Handle all updating activities for this screen'''

        # Handle player input
        self.button.listen(kwargs['events'])
        self.button_2.listen(kwargs['events'])
