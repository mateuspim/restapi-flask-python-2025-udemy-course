"""
blocklist.py

This file contains the blocklist for JWT tokens. It will be imported by
the app and the logout resource to add tokens to the blocklist when users log out.
"""

BLOCKLIST = set()
