import pygame
import constants
from room import Room

class Player(pygame.sprite.Sprite):
    """This is the sprite for the main game character"""

    def __init__(self, position) -> None:
        super().__init__()

        # creates the image for the player
        self.image = pygame.image.load('.\\assets\\player_32x32.png').convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.topleft = position

        # keeps track of whether the character is currently jumping
        self.jumping = False

        # initial jump speed, it decreases during the jump on the way up until it reaches zero 
        # and then turns negative on the way down
        self.jump_speed = constants.MAX_JUMP_SPEED

    def update(self, pressed_keys, room: Room):
        """Updates the position of the player based on keyboard input"""

        # respond to left and right input.  Speed depends on whether the character is jumping
        if self.jumping:
            if pressed_keys[pygame.K_LEFT]:  self.rect.move_ip(-constants.WALK_SPEED_JUMP, 0)
            if pressed_keys[pygame.K_RIGHT]: self.rect.move_ip(constants.WALK_SPEED_JUMP, 0)
        else:
            if pressed_keys[pygame.K_LEFT]:  self.rect.move_ip(-constants.WALK_SPEED, 0)
            if pressed_keys[pygame.K_RIGHT]: self.rect.move_ip(constants.WALK_SPEED, 0)

        # Check for screen boundaries
        if self.rect.right > constants.SCREEN_WIDTH_PIXEL:
            self.rect.right = constants.SCREEN_WIDTH_PIXEL

        elif self.rect.left < 0:
            self.rect.left = 0

        # Handle jumping
        if self.jumping == False:
           if pressed_keys[pygame.K_SPACE]:
               self.jumping = True

        if self.jumping == True:
            self.rect.move_ip(0, -self.jump_speed)

            # during a jump, reduce the speed until terminal velocity of -MAX_JUMP_SPEED 
            if self.jump_speed >= -constants.MAX_JUMP_SPEED:
                self.jump_speed -= constants.GRAVITY
            else:
                self.jump_speed = -constants.MAX_JUMP_SPEED

        else:
            self.rect.move_ip(0, constants.GRAVITY)

        # Check collision with room platforms
        for floor in room.platforms:
            if self.rect.colliderect(floor.rect):
                self.rect.bottom = floor.rect.top
                self.__exit_jump__()
            
    def exit_reached(self, room: Room):
        """Returns true if the player is just above the exit"""
    
        return self.rect.move(0, 2).colliderect(room.exit.rect)

    def __exit_jump__(self):
        if self.jumping:
            self.jump_speed = constants.MAX_JUMP_SPEED
            self.jumping = False

    def draw(self, screen):
        """Paint player on to the screen"""
        screen.blit(self.image, self.rect)
