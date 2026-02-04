print("RUNNING UPDATED HOTEL_SYSTEM")

import json
from room import Room
from guest import Guest
from admin import Admin


class HotelSystem:
    DATA_FILE = "data.json"

    def __init__(self):
        self.rooms = []
        self.guests = []
        self.admins = []
        self.load_data()

    def load_data(self):
        try:
            with open(self.DATA_FILE, "r") as file:
                data = json.load(file)
            # Load rooms, guests and admins defensively using .get and defaults
            # Expected JSON schema shape (simplified):
            # {
            #   "rooms": [{"room_id": "101", "room_type": "single", "price": 50.0, "is_available": true}, ...],
            #   "guests": [{"username": "alice", "password": "pw", "user_id": "g1"}, ...],
            #   "admins": [{"username": "admin", "password": "pw", "user_id": "a1"}, ...]
            # }
            # We read defensively so missing or malformed entries don't crash the app.
            for r in data.get("rooms", []):
                room_id = r.get("room_id")
                room_type = r.get("room_type")
                price = r.get("price", 0.0)
                is_available = r.get("is_available", True)
                # Only append if we have a room_id and type
                if room_id and room_type is not None:
                    self.rooms.append(Room(room_id, room_type, price, is_available))

            for g in data.get("guests", []):
                username = g.get("username")
                password = g.get("password")
                user_id = g.get("user_id", "")
                # Create Guest objects only when both username and password are present.
                # Note: passwords are stored in clear text for this lab; a production
                # system should store only salted hashes.
                if username is not None and password is not None:
                    self.guests.append(Guest(username, password, user_id))

            for a in data.get("admins", []):
                username = a.get("username")
                password = a.get("password")
                user_id = a.get("user_id", "")
                # Similarly create Admin objects only when credentials exist.
                if username is not None and password is not None:
                    self.admins.append(Admin(username, password, user_id))

        except FileNotFoundError:
            pass

    def save_data(self):
        # When saving, avoid accidentally wiping existing guests/admins that
        # might be present on disk but not loaded into memory yet. Read the
        # existing file (if present) and preserve guests/admins when the
        # in-memory lists are empty.
        existing = {}
        try:
            with open(self.DATA_FILE, "r") as f:
                existing = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            existing = {}

        # Build the guests list from memory when available. If in-memory guests
        # is empty we preserve any guests already on disk (avoids accidental
        # deletion when another process or earlier run created users).
        guests_list = [
            {"username": g.username, "password": g.password, "user_id": g.user_id}
            for g in self.guests
        ] if self.guests else existing.get("guests", [])

        admins_list = [
            {"username": a.username, "password": a.password, "user_id": a.user_id}
            for a in self.admins
        ] if self.admins else existing.get("admins", [])

        data = {
            "rooms": [
                {"room_id": r.room_id, "room_type": r.room_type, "price": r.price, "is_available": r.is_available}
                for r in self.rooms
            ],
            "guests": guests_list,
            "admins": admins_list,
        }

        with open(self.DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)

    def authenticate_user(self):
        username = input("Username: ")
        password = input("Password: ")

        # OOP: Polymorphism
        # The authentication routine treats `admins` and `guests` as collections of
        # `User` subtypes. It returns an object that is a `User` subclass (either
        # `Admin` or `Guest`) — the rest of the system can work with that returned
        # object polymorphically. For example, after authentication the code can
        # call admin-specific methods when the object is an Admin or guest-specific
        # methods when it's a Guest. The `isinstance` check in `run` distinguishes
        # the runtime types to show the correct menu.
        # Important: we check admins first so admin usernames can shadow guest
        # usernames if someone mistakenly reused the same name. This is a design
        # choice suitable for a simple lab system.
        for admin in self.admins:
            if admin.username == username and admin.check_password(password):
                return admin

        # Check guests next; return the Guest object when credentials match.
        for guest in self.guests:
            if guest.username == username and guest.check_password(password):
                return guest

        # No matching user found
        return None

    def guest_menu(self, guest):
     while True:
        # Guest menu loop: keeps presenting options until the guest logs out.
        # The `guest` parameter is expected to be a `Guest` instance returned by
        # `authenticate_user`.
        print("\n1. View rooms")
        print("2. Book a room")
        print("3. Logout")
        choice = input("Choose an option: ")

        if choice == "1":
            guest.view_rooms(self.rooms)

        elif choice == "2":
            room_id = input("Enter Room ID to book: ")
            guest.book_room(self.rooms, room_id)
            self.save_data()

        elif choice == "3":
            break

        else:
            print("Invalid choice.")

    def admin_menu(self, admin):
     while True:
        # Admin menu loop: admin can view, add or remove rooms. Note that
        # admin methods mutate the shared `self.rooms` list.
        print("\n1. View rooms")
        print("2. Add room")
        print("3. Remove room")
        print("4. Logout")
        choice = input("Choose an option: ")

        if choice == "1":
            print("\nAll Rooms:")
            for room in self.rooms:
                room.display_info()

        elif choice == "2":
            room_id = input("Room ID: ")
            room_type = input("Room type: ")
            price = float(input("Price: "))
            admin.add_room(self.rooms, Room(room_id, room_type, price))
            self.save_data()

        elif choice == "3":
            room_id = input("Room ID to remove: ")
            admin.remove_room(self.rooms, room_id)
            self.save_data()

        elif choice == "4":
            break
        else:
            print("Invalid choice.")


    def run(self):
        print("Welcome to the Hotel Booking System")

        while True:
            # Main loop: authenticate a user then dispatch to the correct menu.
            user = self.authenticate_user()

            if user is None:
                print("Invalid credentials.")
                continue

            # Polymorphic use site: `user` is a `User` subtype. We branch to the
            # appropriate menu based on its concrete type. This is a common and
            # simple pattern for console-based systems in a lab setting.
            if isinstance(user, Admin):
                self.admin_menu(user)
            else:
                self.guest_menu(user)


def start_hotel_system():
    system = HotelSystem()
    system.run()
