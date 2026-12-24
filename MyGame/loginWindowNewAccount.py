import pygame
import constants
from button import Button
from database import User, db_create_user
from label import Label
from textBox import TextBox
from utils import text_contains_characters


class LoginWindowNewAccount():
    """Class representing the window to create a new account.
    
    Contains three textboxes (for the username, password and password confirmation),
    two buttons (to go back to previous window and attempt creating a new account)
    and a label to display any error messages"""

    def __init__(self, screen: pygame.Surface):
        textbox_size = (170, 30)

        mid_x = screen.get_width() / 2
        mid_y = screen.get_height() / 2

        self.username_textbox = TextBox(
            text = "Username",
            font_colour = constants.BLACK,
            bg_colour = constants.WHITE,
            mid_position = (mid_x, mid_y - 130),
            dimensions = textbox_size,
            selected = True)

        self.password1_textbox = TextBox(
            text = "Password",
            font_colour = constants.BLACK,
            bg_colour = constants.WHITE,
            mid_position = (mid_x, mid_y - 80),
            dimensions = textbox_size,
            selected = False)

        self.password2_textbox = TextBox(
            text = "Confirm Password",
            font_colour = constants.BLACK,
            bg_colour = constants.WHITE,
            mid_position = (mid_x, mid_y - 30),
            dimensions = textbox_size,
            selected = False)

        self.back_button = Button(
            text = "Back",
            colour = constants.BLACK,
            mid_position = (mid_x - 60, mid_y + 60),
            dimensions = (60, 25))

        self.create_account_button = Button(
            text = "Create Account",
            colour = constants.BLACK,
            mid_position = (mid_x + 60, mid_y + 60),
            dimensions = (140, 25))

        self.error_message = Label(
            text = "",
            mid_position = (mid_x, mid_y + 120),
            colour = constants.WHITE,
            text_size = 12
        )

        self.labels = [ self.username_textbox, self.password1_textbox, self.password2_textbox,
                        self.back_button, self.create_account_button,
                        self.error_message ]

        self.selected = self.username_textbox

    def update(self, events):
        """Updates the state of the window based on user inputs"""

        # Work out whether currently selected input textbox should change
        # The selection can change either by clicking on a textbox or by
        # pressing TAB key
        change_selection = False

        for label in self.labels:
            label.update(events)

            if isinstance(label, TextBox):
                if label.mouse_down(events) and label != self.selected:
                    label.selected = True
                    self.selected.selected = False
                    self.selected = label

                elif label.tab_pressed(events):
                    change_selection = True

        if change_selection:
            if self.username_textbox.selected:
                # change selection to the password textbox
                self.username_textbox.selected = False
                self.password1_textbox.selected = True
                self.selected = self.password1_textbox

            elif self.password1_textbox.selected:
                # change selection to the password confirmation textbox
                self.password1_textbox.selected = False
                self.password2_textbox.selected = True
                self.selected = self.password2_textbox

            else:
                # change selection to the username textbox
                self.password2_textbox.selected = False
                self.username_textbox.selected = True
                self.selected = self.username_textbox

    def create_account_ok(self, events):
        """Returns true if the new account was successfully created"""

        # the create account button must have been clicked
        if not self.create_account_button.mouse_down(events):
            return False

        # the username and password must be valid
        if not self.__user_and_password_valid__():
            return False

        # write new account to database
        user = db_create_user(self.username_textbox.input, self.password1_textbox.input)

        if isinstance(user, str):
            # display message if there is an error
            self.error_message.set_text(user)
            return False

        if isinstance(user, User):
            # display message if user already exists
            self.error_message.set_text("User already exists")
            return False

        # new user created successfully
        return True

    def back_button_pressed(self, events):
        """Returns true if back button was clicked"""
        return self.back_button.mouse_down(events)

    def draw(self, screen:pygame.Surface):
        """Paints window on the screen"""
        screen.fill(constants.RED)

        for label in self.labels:
            label.draw(screen)

    def __user_and_password_valid__(self):
        """Returns true if the username and password are valid otherwise display an
        error message and return false"""
        
        username = self.username_textbox.input
        pwd1 = self.password1_textbox.input
        pwd2 = self.password2_textbox.input
        error = ""

        if len(username) < 3:
            error = "Username must be 3 to 12 chars long"
            self.error_message.set_text(error)
            return False

        elif len(pwd1) < 5:
            error = "Password must be 5 to 12 chars long"
            self.error_message.set_text(error)
            return False

        elif not text_contains_characters(pwd1, constants.CHARS_UPPERCASE):
            error = "Password must include uppercase chars"
            self.error_message.set_text(error)
            return False

        elif not text_contains_characters(pwd1, constants.CHARS_LOWERCASE):
            error = "Password must include lowercase chars"
            self.error_message.set_text(error)
            return False

        elif not text_contains_characters(pwd1, constants.CHARS_NUMERIC):
            error = "Password must include numeric chars"
            self.error_message.set_text(error)
            return False

        elif not text_contains_characters(pwd1, constants.CHARS_SPECIAL):
            error = f"Pwd must include special chars: {constants.CHARS_SPECIAL}"
            self.error_message.set_text(error)
            return False

        elif pwd1 != pwd2:
            error = "Both passwords must match"
            self.error_message.set_text(error)
            return False

        self.error_message.set_text("")
        return True