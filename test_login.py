# ABOUTME: Tests for the login module
# ABOUTME: Verifies authentication and login functionality

import pytest
from login import authenticate, login


class TestAuthenticate:
    def test_valid_credentials(self):
        assert authenticate("admin", "secretpassword") is True

    def test_invalid_username(self):
        assert authenticate("nonexistent", "password") is False

    def test_invalid_password(self):
        assert authenticate("admin", "wrongpassword") is False

    def test_empty_username(self):
        assert authenticate("", "password") is False

    def test_empty_password(self):
        """Empty password should always fail authentication."""
        assert authenticate("admin", "") is False

    def test_none_password(self):
        """None password should not authenticate."""
        assert authenticate("admin", None) is False

    def test_whitespace_password(self):
        """Whitespace-only password should fail."""
        assert authenticate("admin", "   ") is False

    def test_partial_password_rejected(self):
        """Partial password should not authenticate (security check)."""
        # "secret" is a substring of "secretpassword" but must not work
        assert authenticate("admin", "secret") is False

    def test_password_substring_rejected(self):
        """Password substring match should not authenticate."""
        assert authenticate("admin", "password") is False


class TestLogin:
    def test_successful_login(self):
        result = login("admin", "secretpassword")
        assert result == "Welcome, admin!"

    def test_failed_login(self):
        result = login("admin", "wrong")
        assert result == "Login failed: Invalid credentials"
