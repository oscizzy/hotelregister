# OOP: Abstraction & Encapsulation
# - Abstraction: This `User` class provides a minimal interface for identity and
#   authentication (username, password, user_id and the `check_password` method).
#   Higher-level code (like the hotel system) doesn't need to know how passwords
#   are stored or compared — it calls `check_password` and gets a boolean result.
# - Encapsulation: The user's credentials are stored as attributes on the
#   instance. In a production system these would be private and hashed; for this
#   university lab the attributes remain simple and accessible but access is
#   intended to be managed through methods like `check_password`.
class User:
    def __init__(self, username: str, password: str, user_id: str):
        self.username = username
        self.password = password
        self.user_id = user_id

    def check_password(self, password: str) -> bool:
        # Simple equality check for the lab. In real systems:
        # - store only salted hashes
        # - use a timing-safe comparison
        # This method provides a single place to change authentication
        # semantics without updating callers.
        return self.password == password
