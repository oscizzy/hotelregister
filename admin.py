from user import User


# OOP: Inheritance & Abstraction
# - Inheritance: `Admin` reuses the identity/authentication features from
#   `User` and adds administrative capabilities.
# - Abstraction: Admin methods (`add_room`, `remove_room`) provide a simple,
#   high-level interface for mutating the rooms collection; callers don't need
#   to know the implementation details of how rooms are stored.
class Admin(User):
    def __init__(self, username: str, password: str, user_id: str):
        super().__init__(username, password, user_id)

    def add_room(self, rooms, room):
        # Add a new Room instance to the shared rooms collection.
        # This is a thin wrapper so the rest of the code can call
        # `admin.add_room(...)` and not worry about how rooms are stored.
        rooms.append(room)
        print("Room added successfully.")

    def remove_room(self, rooms, room_id: str):
        # Find by room_id and remove from the collection. Simple linear
        # search is used because the room list is expected to be small in
        # the lab environment.
        for room in rooms:
            if room.room_id == room_id:
                rooms.remove(room)
                print("Room removed successfully.")
                return
        print("Room not found.")
