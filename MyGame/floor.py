import pygame
import constants
from utils import buildPlatform

class Floor(pygame.sprite.Sprite):
    """This is the sprite of a platform of a given length"""

    def __init__(self, length, position):
        super().__init__()   

        self.length = length

        # Any Sprite should have image and rect members so they can be drawn
        self.image = buildPlatform('floor_grass', self.length)
        self.rect = self.image.get_rect()
        self.rect.topleft = tuple(i* constants.BLOCK_SIZE for i in position)

    def update(self):
        super().update()

        if self.rect.top > constants.SCREEN_HEIGHT_PIXEL:
            self.rect.top = -constants.BLOCK_SIZE
