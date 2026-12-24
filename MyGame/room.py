import pygame
import constants

class Room():
    """Represents a room in the game.  
    
    Each room has an entry and exit positions.  The player starts at the entry position and the 
    room is completed when the player reaches the exit.
    
    Each room contains a collection of platforms over which the player walks and a collection of 
    dangers that kills the player and ends the game."""

    def __init__(self, is_last_room, level, start_position, end_position, 
                 platforms: pygame.sprite.Group, 
                 dangers: pygame.sprite.Group):
        self.is_last_room = is_last_room
        self.level = level
        self.platforms = platforms
        self.dangers = dangers

        self.entry = RoomEntry(start_position)
        self.exit = RoomExit(end_position)

        platforms.add(self.exit)

    def player_start_position(self):
        return self.entry.rect.copy().move(0, -30).midtop

    def update(self):
        """Updates room state"""
        self.platforms.update()
        self.dangers.update()

    def draw(self, screen):
        """Paints the contents of the room on the screen"""
        self.platforms.draw(screen)
        self.dangers.draw(screen)

        self.entry.draw(screen)
        self.exit.draw(screen)


class RoomEntry(pygame.sprite.Sprite):
    """Sprite representing the starting position of the player in a room."""

    def __init__(self, position):
        super().__init__()

        self.image = pygame.image.load(f'.\\assets\\start_32x32.png').convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.topleft = tuple(i* constants.BLOCK_SIZE for i in position)

    def draw(self, screen):
        screen.blit(self.image, self.rect)

class RoomExit(pygame.sprite.Sprite):
    """Sprite representing the position the player must reach to complete the room or level."""

    def __init__(self, position):
        super().__init__()

        self.image = pygame.image.load(f'.\\assets\\exit_26x09.png').convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.topleft = tuple(i* constants.BLOCK_SIZE for i in position)

    def draw(self, screen):
        screen.blit(self.image, self.rect)

