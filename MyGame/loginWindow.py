import pygame
import constants
from button import Button

class LoginWindow():
    """Class representing the main login menu window.
    
    It contains two buttons: one to log in with an existing account and another
    to create a new account."""

    def __init__(self, screen: pygame.Surface):
        button_size = (170, 30)

        mid_x = screen.get_width() / 2 
        mid_y = screen.get_height() / 2 - 30

        self.login_button = Button(
            "Login", constants.WHITE, (mid_x, mid_y - 30), button_size)

        self.new_account_button = Button(
            "Create Account", constants.WHITE, (mid_x, mid_y + 30), button_size)

    def login_button_pressed(self, events):
        """Returns true if the Login button has been pressed"""
        return self.login_button.mouse_down(events)

    def new_account_button_pressed(self, events):
        """Returns true if the Create Account button has been pressed"""
        return self.new_account_button.mouse_down(events)

    def draw(self, screen:pygame.Surface):
        """Paints window on screen"""
        screen.fill(constants.RED)

        self.login_button.draw(screen)
        self.new_account_button.draw(screen)


