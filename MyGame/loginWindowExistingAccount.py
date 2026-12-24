import pygame
import constants
from button import Button
from database import db_get_user
from label import Label
from textBox import TextBox

class LoginWindowExistingAccount():
    """Class representing the Log in window using existing account.
    
    Contains two textboxes (for the username and password), two buttons (one to go back
    to previous window and another one to attempt to log in) and a label to display 
    any error messages."""

    def __init__(self, screen: pygame.Surface):
        textbox_size = (170, 30)
        button_size = (60, 25)

        mid_x = screen.get_width() / 2
        mid_y = screen.get_height() / 2

        self.username_textbox = TextBox(
            text = "Username",
            font_colour = constants.BLACK,
            bg_colour = constants.WHITE,
            mid_position = (mid_x, mid_y - 80),
            dimensions = textbox_size,
            selected = True)

        self.password_textbox = TextBox(
            text = "Password",
            font_colour = constants.BLACK,
            bg_colour = constants.WHITE,
            mid_position = (mid_x, mid_y - 30),
            dimensions = textbox_size,
            selected = False)

        self.back_button = Button(
            text = "Back",
            colour = constants.BLACK,
            mid_position = (mid_x - 40, mid_y + 60),
            dimensions = button_size)

        self.login_button = Button(
            text = "Login",
            colour = constants.BLACK,
            mid_position = (mid_x + 40, mid_y + 60),
            dimensions = button_size)

        self.error_message = Label(
            text = "",
            mid_position = (mid_x, mid_y + 120),
            colour = constants.WHITE,
            text_size = 12
        )

        self.labels = [ self.username_textbox, self.password_textbox,
                        self.back_button, self.login_button, self.error_message ]

        # username textbox initially selected by default
        self.selected = self.username_textbox

        # contains the logged in user
        self.user = None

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
                # change selection to password textbox
                self.username_textbox.selected = False
                self.password_textbox.selected = True
                self.selected = self.password_textbox
            else:
                # change selection to username textbox
                self.username_textbox.selected = True
                self.password_textbox.selected = False
                self.selected = self.username_textbox

    def draw(self, screen:pygame.Surface):
        """Paint window to the screen"""
        screen.fill(constants.RED)

        for label in self.labels:
            label.draw(screen)

    def login_ok(self, events):
        """Returns true if user clicked the login button with correct username and password"""
        if self.login_button.mouse_down(events):
            return self.__user_and_password_valid__(
                self.username_textbox.input,
                self.password_textbox.input)

        return False

    def back_button_pressed(self, events):
        """Returns true if the back button was clicked"""
        return self.back_button.mouse_down(events)

    def get_logged_in_user(self):
        """Returns the logged in user if login was successful or None otherwise"""
        return self.user

    def __user_and_password_valid__(self, username, password):
        """Access the database to check whether the provided username and passwords are correct"""

        self.user = None

        # retrieve user details from database
        user = db_get_user(username)

        if (user == None):
            # show message if user not found
            self.error_message.set_text("User not found!")
            return False

        if (isinstance(user, str)):
            # show message if there was an error accessing the database
            self.error_message.set_text(user)
            return False

        if user.password != self.password_textbox.input:
            # show message if password entered does not match the one in the database
            self.error_message.set_text("Invalid password!")
            return False

        # if login was successful store details of the user and return true
        self.user = user
        return True