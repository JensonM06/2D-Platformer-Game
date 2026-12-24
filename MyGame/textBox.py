import pygame
import time
import constants
from label import Label
from utils import text_contains_characters

class TextBox(Label):
    """ A textbox allows user keyboard input in string form.
    This class inherits from Label    
    """

    def __init__(self, text, font_colour, bg_colour, mid_position, dimensions, selected):
        super().__init__(text, mid_position, font_colour)

        # create a solid rectangle as background
        self.background = pygame.Surface(dimensions)
        self.background.fill(bg_colour)
        self.background_rect = self.background.get_rect()
        self.background_rect.center = self.rect.center

        # selected indicates if the textbox has the focus
        self.original_text = text
        self.selected = selected
        self.original_text_colour = font_colour

        # input contains the value entered in the text box
        self.input = ""

        # maximum value length allowed
        # TODO: this could be made configurable
        self.max_len = 12

    def mouse_hovering(self) -> bool:
        """Returns true if mouse currently hovering over the textbox"""
        return self.background_rect.collidepoint(pygame.mouse.get_pos())

    def mouse_down(self, events):
        """Returns true if textbox is clicked"""
        if self.mouse_hovering():
            for event in events:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    return True

        return False

    def tab_pressed(self, events):
        """Returns true if user pressed TAB while textbox was selected"""
        if self.selected:
            for event in events:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_TAB:
                    return True

        return False

    def draw(self, screen: pygame.Surface):
        """Paints the textbox on the screen"""
        screen.blit(self.background, self.background_rect)

        if self.input == "":
            self.text = self.original_text
            self.text_colour = constants.GRAY_LIGHT
            self.__create_image__()
        else:
            self.text = self.input
            self.text_colour = self.original_text_colour
            self.__create_image__()

        super().draw(screen)

        if self.selected:
            self.__draw_border__(screen)
            self.__draw_cursor__(screen)

    def update(self, events):
        """Updates the state of the textbox based on user inputs"""

        # Exit if the text box is not selected
        if not self.selected:
            return

        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    self.input = self.input[:-1]

                elif len(self.input) >= self.max_len:
                    pass

                elif self.__is_valid_key__(event.unicode):
                    self.input += event.unicode

    def __is_valid_key__(self, character):
        return text_contains_characters(character, constants.CHARS_ALL)

    def __draw_border__(self, screen):
        """Paints a border around the textbox"""
        pygame.draw.rect(screen, constants.BLACK, self.background_rect, width=3)

    def __draw_cursor__(self, screen):
        """Paints vertical blinking cursor at end of text"""

        decimal_part = time.time() % 1

        if decimal_part > 0.5:
            cursor = pygame.Rect(self.rect.topright, (3, self.rect.height-1))

            if self.input == "":
                cursor.center = self.rect.midleft
            else:
                cursor.center = self.rect.midright

            pygame.draw.rect(screen, self.original_text_colour, cursor)