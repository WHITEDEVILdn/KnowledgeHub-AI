"""Compatibility imports for the API routes."""
from .database import Chunk, Document, User, get_db
from .auth import check_password, current_user, hash_password, make_token
