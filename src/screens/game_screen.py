import os
import pygame
import pygame_widgets
from pygame_widgets.button import Button
from depth_incre import Game


class GameScreen():
    '''Defines a basic game screen class used for all of the various screens of the game.'''

    def __init__(self, game: Game):
        ''''''
        self.game = game

    def render_screen(self):
        '''Render all elements for this screen'''
        pass

    def update(self, **kwargs):
        '''Handle all update activities for this screen'''
        pass