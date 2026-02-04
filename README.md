# Hotel Registration System (Simple Console Lab)

This is a small, console-based hotel booking system intended for university
labs and exercises. It keeps the design deliberately simple while demonstrating
basic object-oriented design and JSON persistence.

Key features
- Console-based menus for Guests and Admins
- JSON-backed persistence in `data.json` (rooms, guests, admins)
- Simple OOP model: `User` base class; `Guest` and `Admin` subclasses; `Room` model

Project layout

- `main.py` — program entry point. Calls `start_hotel_system()` and does not
	contain business logic so the system can be imported safely for testing.
- `hotel_system.py` — main application class `HotelSystem`, menus, load/save,
	and authentication logic.
- `user.py` — `User` base class and `check_password` method.
- `guest.py` — `Guest` subclass with `view_rooms` and `book_room`.
- `admin.py` — `Admin` subclass with `add_room` and `remove_room`.
- `room.py` — `Room` model and `display_info` helper.
- `data.json` — persistent JSON store. Created automatically when saving.

Running the app

From the project directory run:

```bash
python3 main.py
```

This starts an interactive console. The program prints a small banner on import
(`hotel_system.py` prints `RUNNING UPDATED HOTEL_SYSTEM`). Use the username and
password stored in `data.json` to log in as a guest or admin.

Data format (`data.json`)

The system uses a simple JSON structure. Example:

```json
{
	"rooms": [
		{"room_id": "101", "room_type": "single", "price": 50.0, "is_available": true}
	],
	"guests": [
		{"username": "alice", "password": "pw", "user_id": "g1"}
	],
	"admins": [
		{"username": "admin", "password": "pw", "user_id": "a1"}
	]
}
```

Notes and lab constraints
- Passwords are stored in clear text for the lab — this is intentional to keep
	the code and exercises simple. Do not use this pattern in production.
- The system is designed for clarity rather than scalability: rooms are stored
	in a list and searched linearly (fine for small datasets used in exercises).
- Do not rename project files: tests and the `main` bootstrap expect the
	filenames shown above.

Extending the project (suggestions)
- Add unit tests that import `hotel_system.HotelSystem` and verify load/save
	behavior and authentication.
- Replace plain-text passwords with hashed passwords and secure comparison.
- Add input validation and better error handling for production-readiness.

If you want, I can also add a small test script that demonstrates logging in
with a guest entry from `data.json` without changing any source files.

License / attribution
This code is intended for educational use.