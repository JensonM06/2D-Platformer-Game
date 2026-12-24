import pygame
import constants

class Fire(pygame.sprite.Sprite):
    """Contains the sprite of a flame"""

    def __init__(self, position, initial_index = 0):
        super().__init__()

        self.image_list = [
            pygame.image.load(f'.\\assets\\fire_00.png').convert_alpha(),
            pygame.image.load(f'.\\assets\\fire_01.png').convert_alpha(),
            pygame.image.load(f'.\\assets\\fire_02.png').convert_alpha()
        ]
        self.position = tuple(i* constants.BLOCK_SIZE for i in position)
        self.period = 0
        self.__set_image(initial_index)

    def update(self):
        super().update()
        
        self.period += 1
        if self.period > 3:
            self.period = 0
            self.__set_image(self.index + 1)       

    def __set_image(self, index):
        self.index = index % len(self.image_list)
        self.image = self.image_list[self.index]
        self.rect = self.image.get_rect()
        self.rect.topleft = self.position