from user import User


# OOP: Inheritance & Polymorphism
# - Inheritance: `Guest` inherits from `User`, reusing username/password storage
#   and the `check_password` behavior.
# - Polymorphism: `Guest` provides its own methods (`view_rooms`, `book_room`) so
#   it can be used where a `User` is expected (e.g. authentication returns a
#   `User` subtype) but exhibit Guest-specific behavior when used by the system.
class Guest(User):
    def __init__(self, username: str, password: str, user_id: str):
        super().__init__(username, password, user_id)
        # bookings is Guest-specific state (not part of the base User)
        self.bookings = []

    def view_rooms(self, rooms):
        # Display a simple, filtered list of rooms that are currently
        # available. This method deliberately prints directly because the
        # application is console-based for the lab.
        print("\nAvailable Rooms:")
        for room in rooms:
            if room.is_available:
                room.display_info()

    def book_room(self, rooms, room_id: str):
        # Attempt to find the room by `room_id` and mark it as booked.
        # This method mutates the shared `rooms` list by flipping the
        # `is_available` flag. It also records the booking on the guest.
        # Note: no concurrency handling — acceptable for this lab.
        for room in rooms:
            if room.room_id == room_id and room.is_available:
                room.is_available = False
                self.bookings.append(room_id)
                print("Room booked successfully.")
                return
        print("Room not available or not found.")

