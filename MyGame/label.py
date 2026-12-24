import pygame
import constants

class Label():
    """A label is just a piece of text on the screen.  It is the base class for buttons and textboxes."""

    def __init__(self, text, mid_position, colour=constants.WHITE, text_size = constants.FONT_SIZE_LABEL):
        self.text = text
        self.mid_position = mid_position
        self.text_size = text_size
        self.text_colour = colour

        self.__create_image__()

    def __create_image__(self):
        font = pygame.font.SysFont(constants.FONT_NAME, self.text_size, bold=True)
        self.image = font.render(self.text, True, self.text_colour)
        self.rect = self.image.get_rect()
        self.rect.center = self.mid_position

    def set_text(self, text):
        """Changes the text of the label"""
        self.text = text
        self.__create_image__()

    def update(self, events):
        """Updates the state of the label depending on keyboard and mouse events"""

        # A label does not do anything special here but it is used in inherited classes
        # In this way we can use polymophism to treat buttons or textboxes generically as labels
        pass

    def draw(self, screen: pygame.Surface):
        """Paints the label on the screen"""
        screen.blit(self.image, self.rect)


