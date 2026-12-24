import pygame
import constants
from loginWindowExistingAccount import LoginWindowExistingAccount
from loginWindowNewAccount import LoginWindowNewAccount
from loginWindow import LoginWindow
from room_manager import RoomManager
from player import Player
from database import db_add_history_entry, db_get_top_scores, db_get_top_user_stats

class Game():
    """Game is the main class of the application and the one than contains the game loop.
    Inside the loop three operations are repeated: process mouse and keyward inputs, 
    update state of objects and paint everything to the screen.  
    The loop is entered by calling the start() method.

    Before being able to play, the user needs to log in with an existing account or 
    create a new account first."""


    # At any time, Game will be in one of these modes
    MODE_LOGIN_MENU = 0
    MODE_LOGIN_EXISTING_ACCOUNT = 1
    MODE_LOGIN_NEW_ACCOUNT = 2
    MODE_GAME_MENU = 3
    MODE_GAME_PLAY = 4
    MODE_GAME_PAUSED = 5
    MODE_GAME_OVER_MENU = 6
    MODE_GAME_STATS_MENU = 7
    MODE_GAME_COMPLETED_MENU = 8
    MODE_GAME_QUIT = 9

    def __init__(self):
        pygame.init()

        # Set up the initial window title, size and application icon
        pygame.display.set_caption("Hell Run Launcher")
        self.screen = pygame.display.set_mode((constants.LOGIN_WIDTH_PIXEL, constants.LOGIN_HEIGHT_PIXEL))
        self.icon = pygame.image.load('.\\assets\\hell_run_icon.png')  
        pygame.display.set_icon(self.icon)

        # store logged in user
        self.logged_user = None

        # current score
        self.score = 0

        # set initial mode to MENU
        self.__change_mode_to__(self.MODE_LOGIN_MENU)

        # Set initial room and player state
        self.__reset__()


    def __reset__(self):
        """Initialises the state of the application to be ready to start a new game"""

        # Create new player and room manager
        self.room_manager = RoomManager()
        self.player = Player(self.room_manager.current_room().player_start_position())
        self.score = 0

    def start(self):
        """Starts the game loop.  It will continue running until user exits the game."""

        # Create a clock to control the framerate refresh
        frame_clock = pygame.time.Clock()

        # This loop runs until the user asks to quit
        while True:
            # capture all input events
            events = pygame.event.get()

            # check if user requested to exit game and if so exit the loop
            if self.__quitRequested__(events):
                break

            # clear the screen to start a new frame
            self.__clearScreen__()

            # depending on the mode we are we handle the events in differet ways
            if self.mode == self.MODE_LOGIN_MENU:
                self.__handle_login_menu__(events)

            elif self.mode == self.MODE_LOGIN_EXISTING_ACCOUNT:
                self.__handle_login_existing_account__(events)
            
            elif self.mode == self.MODE_LOGIN_NEW_ACCOUNT:
                self.__handle_login_new_account__(events)

            elif self.mode == self.MODE_GAME_MENU:
                self.__handle_game_menu__()

            elif self.mode == self.MODE_GAME_PLAY:
                self.__handle_game_play__()

            elif self.mode == self.MODE_GAME_PAUSED:
                self.__handle_game_paused__()

            elif self.mode == self.MODE_GAME_OVER_MENU:
                self.__handle_game_over_menu__()

            elif self.mode == self.MODE_GAME_COMPLETED_MENU:
                self.__handle_game_completed_menu__()

            elif self.mode == self.MODE_GAME_STATS_MENU:
                self.__handle_game_stats_menu__()

            elif self.mode == self.MODE_GAME_QUIT:
                break

            else:
                # if this happens it means there has been a developer error, that is,
                # a new mode has been added but without adding how to handle it
                raise Exception("Invalid game mode. Please contact developer team.")


            # Show the updated frame
            pygame.display.flip()

            # Frame rate control
            frame_clock.tick(60)

        # The main loop has exited so we are done! Time to quit.
        pygame.quit()


    def __quitRequested__(self, events):
        """Returns true if the user is trying to close the application window"""

        # Did the user click the window close button?
        for event in events:
            if event.type == pygame.QUIT:
                return True    
                
        return False
    
    def __handle_login_menu__(self, events):
        """Handles the display of the login menu.  
        This contains two options (buttons), either log in using an existing account 
        or create a new account"""

        if self.window.login_button_pressed(events):
            self.__change_mode_to__(self.MODE_LOGIN_EXISTING_ACCOUNT)

        elif self.window.new_account_button.mouse_down(events):
            self.__change_mode_to__(self.MODE_LOGIN_NEW_ACCOUNT)

        else:
            self.window.draw(self.screen)

    def __handle_login_existing_account__(self, events):
        """Handles the display of the login window for an existing account.

        There are two ways to exit this window, either pressing the back button (and
        go back to the login menu) or successfully login in with username and password
        (in which case the main game menu is displayed)"""

        self.window.update(events)

        if self.window.back_button_pressed(events):
            self.__change_mode_to__(self.MODE_LOGIN_MENU)

        elif self.window.login_ok(events):
            self.__change_mode_to__(self.MODE_GAME_MENU)

        else:
            self.window.draw(self.screen)

    def __handle_login_new_account__(self, events):
        """Handles the display of the create account window.
        
        There are two ways to exit this window, either pressing the back button to cancel
        the creation of the account or successfully creating a new account.  In both cases
        the login menu is displayed"""

        self.window.update(events)

        if self.window.back_button_pressed(events):
            self.__change_mode_to__(self.MODE_LOGIN_MENU)

        elif self.window.create_account_ok(events):
            self.__change_mode_to__(self.MODE_LOGIN_MENU)
        
        else:
            self.window.draw(self.screen)
    
    def __handle_game_menu__(self):
        """Handles the display of the main game menu.
        
        The user can either start the game, quit or display some game statistics."""

        self.__draw_start_menu__()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_s]:
            self.__change_mode_to__(self.MODE_GAME_PLAY)
        elif keys[pygame.K_t]:
            self.__change_mode_to__(self.MODE_GAME_STATS_MENU)
        elif keys[pygame.K_q]:
            self.__change_mode_to__(self.MODE_GAME_QUIT)

    def __handle_game_over_menu__(self):
        """Handles the display of the Game Over menu.
        
        User can either start a new game, quit or go back to the main menu."""

        self.__draw_game_over_menu__(game_completed=False)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_r]:
            self.__change_mode_to__(self.MODE_GAME_PLAY)
        elif keys[pygame.K_m]:
            self.__change_mode_to__(self.MODE_GAME_MENU)
        elif keys[pygame.K_q]:
            self.__change_mode_to__(self.MODE_GAME_QUIT)

    def __handle_game_completed_menu__(self):
        """Handles the display of the Game Completed menu.
        
        User can either quit or go back to the main menu."""

        self.__draw_game_over_menu__(game_completed=True)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_m]:
            self.__change_mode_to__(self.MODE_GAME_MENU)
        elif keys[pygame.K_q]:
            self.__change_mode_to__(self.MODE_GAME_QUIT)


    def __handle_game_play__(self):
        """Handles the mode when the game is in play.  It deals with movement of main player,
        collision detection, painting of all sprites and keeping basic scoring.  User can
        pause the game by pressing 'P'."""

        # simple counter for the score.  This is enough to test the concept for now.
        # TODO: improve scoring system
        self.score += 1

        # Update and draw all objects
        self.__update__()
        self.__draw__()
        self.__draw_game_score__(self.score)

        # collision detection. End game if colliding with any dangers.
        if pygame.sprite.spritecollideany(self.player, self.room_manager.current_room().dangers):
            self.__change_mode_to__(self.MODE_GAME_OVER_MENU)

        # collision detection. Move to next level if exit found
        if self.player.exit_reached(self.room_manager.current_room()):
            if self.room_manager.is_last_room():
                self.__change_mode_to__(self.MODE_GAME_COMPLETED_MENU)
            else:
                self.room_manager.move_to_next_room()
                self.player = Player(self.room_manager.current_room().player_start_position())

        keys = pygame.key.get_pressed()
        if keys[pygame.K_p]:
            self.__change_mode_to__(self.MODE_GAME_PAUSED)

    def __handle_game_paused__(self):
        """Handles the mode when the game is paused.  User can resume the game (R) or quit (Q)."""

        # we draw but do not update the status
        self.__draw__()     
        self.__draw_game_score__(self.score)
        self.__draw_paused_menu__()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_r]:
            self.__change_mode_to__(self.MODE_GAME_PLAY)
        elif keys[pygame.K_q]:
            self.__change_mode_to__(self.MODE_GAME_QUIT)

    def __handle_game_stats_menu__(self):
        """Handles the display of the stats menu.  User can press 'M' to go back to main menu."""

        self.__draw_stats_menu__()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_m]:
            self.__change_mode_to__(self.MODE_GAME_MENU)

    def __update__(self):
        """Update state of game objects"""
        self.room_manager.current_room().update()
        self.player.update(pygame.key.get_pressed(), self.room_manager.current_room())

    def __draw__(self):
        """Paint game objects on screen"""
        self.room_manager.current_room().draw(self.screen)
        self.player.draw(self.screen)

    def __clearScreen__(self):
        """Clears the game screen by filling it with a solid colour"""
        self.screen.fill(constants.WHITE)
                         
    def __draw_start_menu__(self):
        """Paints the main game menu on the screen."""
        self.screen.fill(constants.BLACK)

        mid_x = self.screen.get_width() / 2
        mid_y = self.screen.get_height() / 2

        self.__draw_text_line__('Hell Run Game', mid_x, mid_y - 40, 80)
        self.__draw_text_line__('[S] Start     ', mid_x, mid_y + 40, 30)
        self.__draw_text_line__('[T] Top Scores', mid_x, mid_y + 70, 30)
        self.__draw_text_line__('[Q] Quit      ', mid_x, mid_y + 100, 30)       

    def __draw_paused_menu__(self):
        """Paints a menu with options to Resume game or Quit when the game has been paused."""
        mid_x = self.screen.get_width() / 2
        mid_y = self.screen.get_height() / 2

        self.__draw_text_line__('[R] Resume', mid_x, 100, 30, constants.BLACK)
        self.__draw_text_line__('[Q] Quit  ', mid_x, 130, 30, constants.BLACK)

    def __draw_game_over_menu__(self, game_completed):
        """Paints the Game Over menu.  It also displays a list of top scorers"""
        self.screen.fill(constants.BLACK)

        self.__draw_top_scores__()

        mid_x = self.screen.get_width() / 2
        mid_y = self.screen.get_height() / 2

        if game_completed:
            self.__draw_text_line__('Congratulations !', mid_x, mid_y - 20, 60)
            self.__draw_text_line__('You completed the Game !', mid_x, mid_y + 40, 30)
        else:
            self.__draw_text_line__('Game Over', mid_x, mid_y - 20, 80)
            self.__draw_text_line__('[R] Restart  ', mid_x, mid_y + 60, 30)

        self.__draw_text_line__('[M] Main Menu', mid_x, mid_y + 90, 30)
        self.__draw_text_line__('[Q] Quit     ', mid_x, mid_y + 120, 30)       

    def __draw_stats_menu__(self):
        """Paints two tables, one with top scorers and another with player stats"""
        self.screen.fill(constants.BLACK)

        self.__draw_top_scores__()
        self.__draw_user_stats__()

        mid_x = self.screen.get_width() / 2
        mid_y = self.screen.get_height() / 2

        self.__draw_text_line__('[M] Main Menu', mid_x, mid_y + 150, 30)

    def __draw_top_scores__(self):
        """Paints table with top three scorers"""

        # read list of top scorers from the database        
        scores = db_get_top_scores(3)

        # do not draw if there was an error getting top scores
        if (isinstance(scores, str)):
            return

        mid_x = self.screen.get_width() / 2

        self.__draw_text_line__('Top Scores', mid_x, 25, 20)
        self.__draw_text_line__('_' * 55, mid_x, 30, 20)

        format_str = "{:<12}{:>12,}{:>30}"

        y_pos = 65
        for score in scores:
            text = format_str.format(score.user, score.score, score.date_time)
            self.__draw_text_line__(text, mid_x, y_pos, 20)
            y_pos += 35

    def __draw_user_stats__(self):
        """Paints table with statistics of the five players with most games"""

        # read list of five player stats from database
        stats = db_get_top_user_stats(5)

        # do not draw if there was an error getting stats
        if (isinstance(stats, str)):
            return
        
        mid_x = self.screen.get_width() / 2
        mid_y = self.screen.get_height() / 2

        header = "{:<12}{:>12}{:>12}{:>12}{:>12}".format("user", "total games", "Max score", "Min score", "Avg Score")
        format_str = "{:<12}{:>12,}{:>12,}{:>12,}{:>12.2f}"

        self.__draw_text_line__(header, mid_x, mid_y - 30, 20)
        self.__draw_text_line__('_' * 60, mid_x, mid_y - 25, 20)

        y_pos = mid_y
        for stat in stats:
            text = format_str.format(stat.user, stat.count, stat.max_score, stat.min_score, stat.avg_score)
            self.__draw_text_line__(text, mid_x, y_pos, 20)
            y_pos += 35

        
    def __draw_text_line__(self, text, x, y, text_size, font_colour=constants.WHITE):
        """Writes a line of text to the screen.  This can be used when painting the menus"""

        font = pygame.font.SysFont(constants.FONT_NAME, text_size, bold = True)
        text_surf = font.render(text, True, font_colour)
        rect = text_surf.get_rect()
        rect.center = (x, y)
        
        self.screen.blit(text_surf, rect)

    def __draw_game_score__(self, score):
        """Paints the current score to the screen"""

        mid_x = self.screen.get_width() / 2
        self.__draw_text_line__("Score: " + str(score), mid_x, 20, 20, constants.BLACK)
        self.__draw_text_line__("Level: " + str(self.room_manager.current_level()), 60, 20, 20, constants.BLUE)

    def __change_mode_to__(self, new_mode):
        """Takes necessary actions when entering a new mode.
        
        self.window contains the active login window until the user successfully logs in."""

        # perform any mode change specific actions
        if new_mode == self.MODE_LOGIN_MENU:
            self.window = LoginWindow(self.screen)
        
        elif new_mode == self.MODE_LOGIN_EXISTING_ACCOUNT:
            self.window = LoginWindowExistingAccount(self.screen)

        elif new_mode == self.MODE_LOGIN_NEW_ACCOUNT:
            self.window = LoginWindowNewAccount(self.screen)

        elif new_mode == self.MODE_GAME_MENU:
            # first time we show the main game menu we need to store the logged in user so we can use it to 
            # access the database
            if self.logged_user == None:
                self.logged_user = self.window.get_logged_in_user()
    
            # change the size and title of the screen
            self.screen = pygame.display.set_mode((constants.SCREEN_WIDTH_PIXEL, constants.SCREEN_HEIGHT_PIXEL))
            self.window = None
            pygame.display.set_caption("Hell Run")

        elif new_mode == self.MODE_GAME_PLAY:
            # reset the game when we start a new one, except when resuming the game from paused mode
            if self.mode != self.MODE_GAME_PAUSED:
                self.__reset__()

        elif new_mode == self.MODE_GAME_OVER_MENU or new_mode == self.MODE_GAME_COMPLETED_MENU:
            # write user score to the database when game is over
            db_add_history_entry(self.logged_user.user, self.score)

        # change to new mode
        self.mode = new_mode
