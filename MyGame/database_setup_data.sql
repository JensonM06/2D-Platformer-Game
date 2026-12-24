-- grass floor
INSERT INTO image (image_id, image_name) VALUES (1, "floor");

-- fire
INSERT INTO image (image_id, image_name) VALUES (2, "fire");

-- Room 1
INSERT INTO room (room_id, last_room, entrance_x, entrance_y, exit_x, exit_y)
    VALUES (1, 0, 1, 28, 48, 29);

INSERT INTO room_object (room_id, object_type, position_x, position_y, length, image_id)
    VALUES (1, "platform", 0, 30, 48, 1);
INSERT INTO room_object (room_id, object_type, position_x, position_y, length, image_id)
    VALUES (1, "danger", 20, 29, 1, 2);

-- Room 2
INSERT INTO room (room_id, last_room, entrance_x, entrance_y, exit_x, exit_y)
    VALUES (2, 0, 2, 28, 48, 29);
INSERT INTO room_object (room_id, object_type, position_x, position_y, length, image_id)
    VALUES (2, "platform", 2, 30, 5, 1);
INSERT INTO room_object (room_id, object_type, position_x, position_y, length, image_id)
    VALUES (2, "platform", 12, 27, 7, 1);
INSERT INTO room_object (room_id, object_type, position_x, position_y, length, image_id)
    VALUES (2, "platform", 25, 24, 5, 1);
INSERT INTO room_object (room_id, object_type, position_x, position_y, length, image_id)
    VALUES (2, "platform", 38, 30, 5, 1);
INSERT INTO room_object (room_id, object_type, position_x, position_y, length, image_id)
    VALUES (2, "danger", 0, 34, 50, 2);

-- Room 3
INSERT INTO room (room_id, last_room, entrance_x, entrance_y, exit_x, exit_y)
    VALUES (3, 1, 0, 15, 20, 14);

INSERT INTO room_object (room_id, object_type, position_x, position_y, length, image_id)
    VALUES (3, "platform", 0, 17, 3, 1);
INSERT INTO room_object (room_id, object_type, position_x, position_y, length, image_id)
    VALUES (3, "platform", 12, 30, 26, 1);
INSERT INTO room_object (room_id, object_type, position_x, position_y, length, image_id)
    VALUES (3, "platform", 20, 26, 4, 1);
INSERT INTO room_object (room_id, object_type, position_x, position_y, length, image_id)
    VALUES (3, "platform", 44, 26, 3, 1);
INSERT INTO room_object (room_id, object_type, position_x, position_y, length, image_id)
    VALUES (3, "platform", 35, 22, 3, 1);
INSERT INTO room_object (room_id, object_type, position_x, position_y, length, image_id)
    VALUES (3, "platform", 44, 18, 3, 1);
INSERT INTO room_object (room_id, object_type, position_x, position_y, length, image_id)
    VALUES (3, "platform", 25, 14, 13, 1);
INSERT INTO room_object (room_id, object_type, position_x, position_y, length, image_id)
    VALUES (3, "danger", 18, 29, 12, 2);
INSERT INTO room_object (room_id, object_type, position_x, position_y, length, image_id)
    VALUES (3, "danger", 0, 34, 50, 2);


