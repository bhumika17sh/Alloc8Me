"""
Authentication utility functions for cloth rental application.
"""

import streamlit as st
import hashlib
from typing import Optional, Dict
from .database import get_user_by_email, create_user

def hash_password(password: str) -> str:
    """Hash a password using SHA256."""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password: str, hashed: str) -> bool:
    """Verify a password against its hash."""
    return hash_password(password) == hashed

def login_user(email: str, password: str) -> Optional[Dict]:
    """Authenticate a user."""
    user = get_user_by_email(email)
    if user and verify_password(password, user['password']):
        return user
    return None

def register_user(name: str, email: str, password: str, user_type: str, phone: str, location: str) -> tuple:
    """Register a new user."""
    # Check if user already exists
    existing_user = get_user_by_email(email)
    if existing_user:
        return False, "Email already registered"
    
    # Create new user
    hashed_password = hash_password(password)
    user_id = create_user(name, email, hashed_password, user_type, phone, location)
    return True, user_id

def init_session_state():
    """Initialize session state variables."""
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'user' not in st.session_state:
        st.session_state.user = None
    if 'page' not in st.session_state:
        st.session_state.page = 'home'

def logout():
    """Log out the current user."""
    st.session_state.logged_in = False
    st.session_state.user = None
    st.session_state.page = 'home'

def is_logged_in() -> bool:
    """Check if a user is logged in."""
    return st.session_state.get('logged_in', False)

def get_current_user() -> Optional[Dict]:
    """Get the current logged-in user."""
    return st.session_state.get('user', None)

def require_login():
    """Decorator to require login for a page."""
    if not is_logged_in():
        st.warning("Please login to access this page")
        st.stop()
