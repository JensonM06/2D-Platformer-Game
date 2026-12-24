import pygame
import constants
from database import DbRoom, DbRoomObject, db_get_room
from floor import Floor
from fire import Fire
from room import Room

class RoomManager():
    """This class manages the list of available rooms in the game and keeps track of the current one.
    
    It loads the rooms and their objects from the database.
    """

    def __init__(self):
        # initial room and its index
        self.room_number = 1
        self.room = self.__get_room__(self.room_number)
    
    def current_room(self):
        """Returns the room the player is currently on"""
        return self.room

    def is_last_room(self):
        """Return true if player is currently in the last room of the game"""
        return self.room.is_last_room

    def current_level(self):
        """Return the level of the current room"""
        return self.room_number

    def move_to_next_room(self):
        """Update the current room to the next one unless we are already in the last room"""
        if self.is_last_room():
            return None

        self.room_number += 1
        self.room = self.__get_room__(self.room_number)

    def __get_room__(self, room_number):
        """Private method that returns the room object with index 'room_number'"""

        # Each room holds two lists of sprites: platforms and dangers
        # Platforms contains sprites that the main character can step on
        # dangers contains sprites that will end the game if player collides with them

        db_room = db_get_room(room_number)

        platforms = self.__get_platforms__(db_room)
        dangers = self.__get_dangers__(db_room)

        return Room(db_room.is_last_room, db_room.room_id, db_room.entrance, db_room.exit, platforms, dangers)

    def __get_platforms__(self, db_room: DbRoom):
        """Extracts list of platform objects (i.e. those the player can stand on) from the provided room"""

        platforms = self.__get_objects_of_type__(db_room, constants.DATABASE_OBJECT_TYPE_PLATFORM)
        return platforms
    
    def __get_dangers__(self, db_room: DbRoom):
        """Extracts list of danger objects (those that can kill the player) from the provided room"""

        dangers = self.__get_objects_of_type__(db_room, constants.DATABASE_OBJECT_TYPE_DANGER)
        return dangers

    def __get_objects_of_type__(self, db_room: DbRoom, object_type):        
        """Filters room objects by type: platform or danger"""
        sprite_group = pygame.sprite.Group()

        for obj in db_room.objects:
            # Filter by object type
            if obj.object_type == object_type:
                sprite = self.__get_sprite_for_object__(obj)

                if sprite:
                    sprite_group.add(sprite)

        return sprite_group
    
    def __get_sprite_for_object__(self, obj:DbRoomObject):
        """Constructs an sprite for the object"""

        if obj.image_name == constants.DATABASE_IMAGE_NAME_FLOOR:
            return Floor(obj.length, obj.position)
        
        if obj.image_name == constants.DATABASE_IMAGE_NAME_FIRE:
            sprite = pygame.sprite.Group()

            position_x = obj.position[0]
            position_y = obj.position[1]

            for x in range(0, obj.length):
                sprite.add(Fire((position_x + x, position_y), x))
            
            return sprite
