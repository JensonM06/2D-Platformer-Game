import pygame
import constants
from label import Label

class Button(Label):
    """A Button is a clickable Label from which it inherits."""

    def __init__(self, text, colour, mid_position, dimensions):
        super().__init__(text, mid_position, colour)
        self.border = pygame.Rect((0,0), dimensions)
        self.border.center = self.rect.center

    def mouse_hovering(self) -> bool:
        """Returns true if mouse currently hovering over the button"""
        return self.border.collidepoint(pygame.mouse.get_pos())

    def mouse_down(self, events):
        """Returns true if button is clicked"""
        if self.mouse_hovering():
            for event in events:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    return True

        return False

    def draw(self, screen: pygame.Surface):
        """Paints the button on the screen"""

        # Change colour of text if the mouse is hovering over the button
        if self.mouse_hovering():
            self.text_colour = constants.BLACK
            self.__create_image__()
        else:
            self.text_colour = constants.WHITE
            self.__create_image__()

        pygame.draw.rect(screen, constants.GRAY_DARK, self.border)
        super().draw(screen)