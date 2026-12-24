import sqlite3
from datetime import datetime
import constants

"""This module contains all code relating to database access."""

def db_setup_database():
    """ creates database, tables and initial data if they do not already exist

    Returns: True if successful or error message if there is an error
    """

    # First creates the tables and if successful ...
    tables_ok = __db_setup_database_tables__()
    if tables_ok != True:
        return tables_ok

    # then insert initial data (like list of rooms in the game)
    return __db_setup_database_data__()

def __db_setup_database_tables__():
    """ creates database and tables if they do not already exist

    Returns: True if successful or error message if there is an error
    """

    # Read database set up script from file
    try:
        with open("database_setup_tables.sql") as sql_file:
            sql_setup_script = sql_file.read()
    except Exception as error:
        print(error)
        return "Error setting up database tables"

    # Apply script to create tables
    try:
        conn = sqlite3.connect(constants.DATABASE_NAME)
        conn.executescript(sql_setup_script)
        return True

    except Exception as error:
        print(error)
        return "Error setting up database"

    finally:
        if conn:
            conn.close()    

def __db_setup_database_data__():
    """ insert initial data into database if it does not already exist

    Returns: True if successful or error message if there is an error
    """
    # Exit early if table already exists
    if __db_is_data_initialised__() == True:
        return True

    # Read database set up script from file
    try:
        with open("database_setup_data.sql") as sql_file:
            sql_setup_script = sql_file.read()
    except Exception as error:
        print(error)
        return "Error setting up database tables"

    # Apply script
    try:
        conn = sqlite3.connect(constants.DATABASE_NAME)
        conn.executescript(sql_setup_script)
        return True

    except Exception as error:
        print(error)
        return "Error setting up database"

    finally:
        if conn:
            conn.close()    

def __db_is_data_initialised__():
    """ Check whether data has already been created
   
    Returns:
        True if data already exists
        Str:  error message if there is an error
    """
    try:
        conn = sqlite3.connect(constants.DATABASE_NAME)
        cursor = conn.cursor()

        sql = """SELECT COUNT(*) FROM room_object """
        cursor.execute(sql)
        data = cursor.fetchone()
        row_count = data[0]

        return row_count > 0

    except Exception as error:
        print(error)
        return "Error checking data exists in database"
    
    finally:
        if conn:
            conn.close()


def db_get_user(username):
    """ Retrieves a user from the database

    Args:
        username: name of the user to retrieve
    
    Returns:
        User object if the username exists in the database
        None: if user does not exists in the database
        Str:  error message if there is an error
    """
    try:
        conn = sqlite3.connect(constants.DATABASE_NAME)
        cursor = conn.cursor()

        sql = """SELECT name, password FROM user where name = ?"""
        cursor.execute(sql, (username, ))
        data = cursor.fetchone()

        if data is None:
            return None

        user = User(data[0], data[1])
        return user

    except Exception as error:
        print(error)
        return "Error reading user from database"
    
    finally:
        if conn:
            conn.close()

def db_create_user(username, password):
    """ Adds a user to the database

    Args:
        username: name of the user to add
        password: the password to store for the user
    
    Returns:
        True: if user added successfully
        User object: if the username already exists in the database
        String message: if there is an error
    """

    # check if the user already exists
    user = db_get_user(username)

    # if the user exists or there is an error return
    if user != None:
        return user

    # user does not exist so create it
    try:
        conn = sqlite3.connect(constants.DATABASE_NAME)
        cursor = conn.cursor()

        sql = """INSERT INTO user (name, password) VALUES (?, ?)"""
        cursor.execute(sql, (username, password))
        conn.commit()

        return True

    except Exception as error:
        print(error)
        return "Error saving user to database"
    
    finally:
        if conn:
            conn.close()

def db_add_history_entry(username, score):
    """ Adds a new entry to the history table in the database

    Args:
        username: name of the user to which the entry belongs to
        score: the score achieved
    
    Returns:
        True: if entry added successfully
        String message: if there is an error
    """

    try:
        conn = sqlite3.connect(constants.DATABASE_NAME)
        cursor = conn.cursor()

        sql = """INSERT INTO history (user_name, date_time, score) VALUES (?, ?, ?)"""
        date_time = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        cursor.execute(sql, (username, date_time, score))
        conn.commit()

        return True

    except Exception as error:
        print(error)
        return "Error saving user history entry to database"
    
    finally:
        if conn:
            conn.close()

def db_get_top_scores(top_n):
    """ Retrieves top history scores 

    Args:
        top_n: number of results to retrieve from database
    
    Returns:
        List of up to n history objects if successful
        Str:  error message if there is an error
    """
    try:
        top = []

        conn = sqlite3.connect(constants.DATABASE_NAME)
        cursor = conn.cursor()

        sql = """SELECT user_name, date_time, score 
            FROM history 
            ORDER BY score DESC
            LIMIT ?"""
        cursor.execute(sql, (top_n, ))
        data = cursor.fetchall()

        for record in data:
            history = History(record[0], record[1], record[2])
            top.append(history)

        return top

    except Exception as error:
        print(error)
        return "Error reading history from database"
    
    finally:
        if conn:
            conn.close()    

def db_get_top_user_stats(top_n):
    """ Retrieves list of top users by number of games played

    Args:
        top_n: max number of records to retrieve from database
    
    Returns:
        List of up to n stats objects if successful
        Str:  error message if there is an error
    """
    try:
        top = []

        conn = sqlite3.connect(constants.DATABASE_NAME)
        cursor = conn.cursor()

        sql = """SELECT user_name, MAX(score), MIN(score), AVG(score), COUNT(*) 
            FROM history 
            GROUP BY user_name
            ORDER BY COUNT(*) DESC
            LIMIT ?"""
        cursor.execute(sql, (top_n, ))
        data = cursor.fetchall()

        for record in data:
            stats = Stats(record[0], record[1], record[2], record[3], record[4])
            top.append(stats)

        return top

    except Exception as error:
        print(error)
        return "Error reading history from database"
    
    finally:
        if conn:
            conn.close()    

def db_get_room(room_id):
    """ Retrieves a room from the database

    Args:
        room_id: id of the room to retrieve
    
    Returns:
        DbRoom object if the room_id exists in the database
        None: if room does not exists in the database
        Str:  error message if there is an error
    """
    try:
        conn = sqlite3.connect(constants.DATABASE_NAME)
        cursor = conn.cursor()

        sql = """
            SELECT r.last_room, r.entrance_x, r.entrance_y, r.exit_x, r.exit_y,
                   ro.object_type, ro.position_x, ro.position_y, ro.length,
                   im.image_id, im.image_name 
            FROM room r
                INNER JOIN room_object ro ON r.room_id = ro.room_id
                INNER JOIN image im ON ro.image_id = im.image_id
            WHERE r.room_id = ?
        """

        cursor.execute(sql, (room_id, ))
        data = cursor.fetchall()

        room = None

        for record in data:
            if room is None:
                last_room = record[0]
                entrance = (record[1], record[2])
                exit = (record[3], record[4])

                room = DbRoom(room_id, last_room, entrance, exit)
            
            object_type = record[5]
            position = (record[6], record[7])
            length = record[8]
            image_id = record[9]
            image_name =record[10]

            roomObject = DbRoomObject(object_type, position, length, image_id, image_name)
            room.add_object(roomObject)

        return room

    except Exception as error:
        print(error)
        return "Error reading room from database"
    
    finally:
        if conn:
            conn.close()

class User():
    """Represents user entry from the database"""

    def __init__(self, username, password):
        self.user = username
        self.password = password

class History():
    """Represents a user's game score"""

    def __init__(self, username, date_time, score):
        self.user = username
        self.date_time = date_time
        self.score = score

class Stats():
    """Represents user statistics"""

    def __init__(self, username, max_score, min_score, avg_score, count):
        self.user = username
        self.max_score = max_score
        self.min_score = min_score
        self.avg_score = avg_score
        self.count = count

class DbRoom():
    """Represents a room record from the database"""
    def __init__(self, room_id, last_room, entrance, exit):
        self.room_id = room_id
        self.is_last_room = bool(last_room)
        self.entrance = entrance
        self.exit = exit
        self.objects = []
    
    def add_object(self, room_object):
        self.objects.append(room_object)
    
class DbRoomObject():
    """Represents a room object, e.g. floor or fire object, from the database"""
    def __init__(self, object_type, position, length, image_id, image_name):
        self.object_type = object_type
        self.position = position
        self.length = length
        self.image_id = image_id
        self.image_name = image_name


