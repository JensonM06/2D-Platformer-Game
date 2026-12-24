from game import Game
from database import db_setup_database
import os 

def main():
    """ Entry point for the application """

    # windows should be centered on screen
    # pygame uses this environment variable when opening a window
    os.environ['SDL_VIDEO_CENTERED'] = '1'

    # set up sqlite database
    db_ok = db_setup_database()

    if db_ok == True:
        # start the game if database set up successfully
        game = Game()
        game.start()
    else:
        # otherwise print error and exit
        print(db_ok)

if __name__ == '__main__':
    main()



