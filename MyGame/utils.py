import pygame
import constants

def buildPlatform(floor_type, midCount):
    """Creates a sprite of given length by joining together smaller images.
    This allows for example building platforms of different sizes"""

    left = pygame.image.load(f'.\\assets\\{floor_type}_left_16x16.png').convert()
    mid = pygame.image.load(f'.\\assets\\{floor_type}_mid_16x16.png').convert()
    right = pygame.image.load(f'.\\assets\\{floor_type}_right_16x16.png').convert()

    width = (midCount + 2) * constants.BLOCK_SIZE
    height = constants.BLOCK_SIZE
    surf = pygame.Surface((width, height))
    
    i = 1
    surf.blit(left,(0,0))

    while i <= midCount:
        surf.blit(mid, (16*i, 0))
        i += 1

    surf.blit(right, (16*i, 0))
    return surf

def text_contains_characters(text, allowed):
    """Returns true if all characters in text are made up of characters in the allowed list"""

    for character in text:
        if character in allowed:
            return True
    
    return False
    