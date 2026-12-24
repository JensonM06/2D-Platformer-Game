# sprite sizes are normally multiples of block size
BLOCK_SIZE = 16

# size of screen during login
LOGIN_WIDTH_PIXEL = 300
LOGIN_HEIGHT_PIXEL = 450

# size of screen during game
SCREEN_WIDTH_BLOCK = 50
SCREEN_HEIGHT_BLOCK = 35

SCREEN_WIDTH_PIXEL = BLOCK_SIZE * SCREEN_WIDTH_BLOCK
SCREEN_HEIGHT_PIXEL = BLOCK_SIZE * SCREEN_HEIGHT_BLOCK

# controls normal walk speed and during jumping of the main character
WALK_SPEED = 2
WALK_SPEED_JUMP = 3
MAX_JUMP_SPEED = 12
GRAVITY = 1

# Colours
BLACK = (0, 0, 0)
RED = (140, 0, 0)
BLUE = (0, 0, 200)
WHITE = (255, 255, 255)
GRAY_DARK = (35, 35, 35)
GRAY_LIGHT = (160, 160, 160)

# constants defining allowed characters in entry boxes
CHARS_UPPERCASE = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
CHARS_LOWERCASE = "abcdefghijklmnopqrstuvwxyz"
CHARS_NUMERIC = "0123456789"
CHARS_SPECIAL = "!?$&*-_#~%@"
CHARS_ALL = CHARS_UPPERCASE + CHARS_LOWERCASE + CHARS_NUMERIC + CHARS_SPECIAL

# default font name and size
FONT_NAME = "Courier"
FONT_SIZE_LABEL = 15

# name of database used by the application
DATABASE_NAME = "Game.db"

DATABASE_OBJECT_TYPE_PLATFORM = "platform"
DATABASE_OBJECT_TYPE_DANGER = "danger"
DATABASE_IMAGE_NAME_FLOOR = "floor"
DATABASE_IMAGE_NAME_FIRE = "fire"