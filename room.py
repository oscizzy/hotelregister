# OOP: Encapsulation & Abstraction
# - Encapsulation: `Room` stores the state for a single room (id, type, price,
#   availability). The `is_available` flag is the internal state that other code
#   should consult via exposed methods/attributes.
# - Abstraction: `display_info` exposes a simple, human-readable representation
#   of the room; callers don't need to build the string themselves.
class Room:
    def __init__(self, room_id: str, room_type: str, price: float, is_available: bool = True):
        # Constructor sets the primary attributes for a room. `is_available`
        # defaults to True to indicate the room can be booked.
        self.room_id = room_id
        self.room_type = room_type
        self.price = price
        self.is_available = is_available

    def display_info(self):
        # Print a human readable summary for console UIs. Kept simple for the lab.
        status = "Available" if self.is_available else "Booked"
        print(
            f"Room ID: {self.room_id} | "
            f"Type: {self.room_type} | "
            f"Price: ${self.price} | "
            f"Status: {status}"
        )
