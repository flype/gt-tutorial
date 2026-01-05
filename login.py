# ABOUTME: Simple login module for authentication
# ABOUTME: Validates user credentials against stored users

USERS = {
    "admin": "secretpassword",
    "user1": "password123",
}


def authenticate(username: str, password: str) -> bool:
    """Authenticate a user with username and password.

    Args:
        username: The username to authenticate
        password: The password to verify

    Returns:
        True if authentication succeeds, False otherwise
    """
    if username not in USERS:
        return False

    if not password:
        return False

    stored_password = USERS[username]
    return password == stored_password


def login(username: str, password: str) -> str:
    """Attempt to login and return status message.

    Args:
        username: The username
        password: The password

    Returns:
        Success or failure message
    """
    if authenticate(username, password):
        return f"Welcome, {username}!"
    return "Login failed: Invalid credentials"
