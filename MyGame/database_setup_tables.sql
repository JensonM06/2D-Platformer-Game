-- user table for tracking registered users
CREATE TABLE IF NOT EXISTS user (
    name TEXT PRIMARY KEY,
    password TEXT NOT NULL
);

-- history table for tracking games played
CREATE TABLE IF NOT EXISTS history (
    history_id INTEGER PRIMARY KEY,
    user_name TEXT NOT NULL,
    date_time TEXT NOT NULL,
    score INTEGER,
    FOREIGN KEY (user_name) REFERENCES user (name)
);

---------------
-- Create images
---------------
-- stores list of images for room objects
CREATE TABLE IF NOT EXISTS image (
    image_id INTEGER PRIMARY KEY,
    image_name TEXT NOT NULL
);


---------------
-- Create rooms
---------------
CREATE TABLE IF NOT EXISTS room (
    room_id INTEGER PRIMARY KEY,
    last_room BOOLEAN NOT NULL DEFAULT 0 CHECK (last_room IN (0,1)),
    entrance_x INTEGER NOT NULL,
    entrance_y INTEGER NOT NULL,
    exit_x INTEGER NOT NULL,
    exit_y INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS room_object (
    object_id INTEGER PRIMARY KEY,
    object_type TEXT NOT NULL,
    room_id INTEGER NOT NULL,
    position_x INTEGER NOT NULL,
    position_y INTEGER NOT NULL,
    length INTEGER NOT NULL,
    image_id INTEGER NOT NULL,
    FOREIGN KEY (room_id) REFERENCES room (room_id),
    FOREIGN KEY (image_id) REFERENCES image (image_id)
);
