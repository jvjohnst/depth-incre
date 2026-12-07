import os
import pygame
import pygame_widgets
from pygame_widgets.button import Button
from pygame_widgets.textbox import TextBox

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1000,700))
clock = pygame.time.Clock()
running = True
dt = 0
time_elapsed_since_last_action = 0


# Resource to Increment
metals = 0

# button = Button(screen, 100, 100, 300, 150, text='Click Me', onClick=lambda: print('click'))

# textbox = TextBox(screen, 100, 100, 800, 80, fontSize=50,
#                   borderColour=(255, 0, 0), textColour=(0, 200, 0),
#                 radius=10, borderThickness=5, placeholderText=f'Metals: {metals}')

# test_surface = pygame.Surface((200,100))
# test_surface.fill('Blue')

font = pygame.font.Font(os.path.join('resources', 'FORCED SQUARE.ttf'), 18)


while running:

    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False

    time_elapsed_since_last_action += dt
    if time_elapsed_since_last_action > 1000:
        metals += 1
        time_elapsed_since_last_action = 0 # reset it to 0 so you can count again
        print(metals)
    

    screen.fill("grey")

    # Render a new font with the correct # on it:
    text_surface = font.render(f'Metals: {metals}', True, 'Black')
    text_rect = text_surface.get_rect(center=(300, 200))
    screen.blit(text_surface, text_rect)

    keys = pygame.key.get_pressed()
    
    if keys[pygame.K_q]:
        running = False

    pygame_widgets.update(events)
    pygame.display.flip()

    dt = clock.tick(60) #/ 1000 # limits FPS to 60


pygame.quit()