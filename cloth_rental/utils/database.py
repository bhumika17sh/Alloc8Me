"""
Database utility functions for cloth rental application.
Handles CSV-based data storage and retrieval.
"""

import pandas as pd
import os
from datetime import datetime
from typing import Optional, List, Dict

# Data directory path
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')

def ensure_data_files():
    """Ensure all required CSV files exist."""
    os.makedirs(DATA_DIR, exist_ok=True)
    
    # Users file
    users_file = os.path.join(DATA_DIR, 'users.csv')
    if not os.path.exists(users_file):
        df = pd.DataFrame(columns=['user_id', 'name', 'email', 'password', 'user_type', 'phone', 'location', 'rating', 'total_reviews', 'joined_date'])
        df.to_csv(users_file, index=False)
    
    # Clothes file
    clothes_file = os.path.join(DATA_DIR, 'clothes.csv')
    if not os.path.exists(clothes_file):
        df = pd.DataFrame(columns=['cloth_id', 'owner_id', 'title', 'description', 'category', 'size', 'color', 'brand', 'price_per_day', 'deposit', 'location', 'status', 'images', 'created_date', 'rating', 'total_reviews'])
        df.to_csv(clothes_file, index=False)
    
    # Bookings file
    bookings_file = os.path.join(DATA_DIR, 'bookings.csv')
    if not os.path.exists(bookings_file):
        df = pd.DataFrame(columns=['booking_id', 'cloth_id', 'renter_id', 'owner_id', 'start_date', 'end_date', 'total_days', 'total_price', 'status', 'booking_date', 'washing_status', 'shipping_status'])
        df.to_csv(bookings_file, index=False)
    
    # Reviews file
    reviews_file = os.path.join(DATA_DIR, 'reviews.csv')
    if not os.path.exists(reviews_file):
        df = pd.DataFrame(columns=['review_id', 'booking_id', 'cloth_id', 'reviewer_id', 'reviewee_id', 'rating', 'comment', 'review_date'])
        df.to_csv(reviews_file, index=False)

def load_users() -> pd.DataFrame:
    """Load users data."""
    ensure_data_files()
    return pd.read_csv(os.path.join(DATA_DIR, 'users.csv'))

def save_users(df: pd.DataFrame):
    """Save users data."""
    df.to_csv(os.path.join(DATA_DIR, 'users.csv'), index=False)

def load_clothes() -> pd.DataFrame:
    """Load clothes data."""
    ensure_data_files()
    return pd.read_csv(os.path.join(DATA_DIR, 'clothes.csv'))

def save_clothes(df: pd.DataFrame):
    """Save clothes data."""
    df.to_csv(os.path.join(DATA_DIR, 'clothes.csv'), index=False)

def load_bookings() -> pd.DataFrame:
    """Load bookings data."""
    ensure_data_files()
    return pd.read_csv(os.path.join(DATA_DIR, 'bookings.csv'))

def save_bookings(df: pd.DataFrame):
    """Save bookings data."""
    df.to_csv(os.path.join(DATA_DIR, 'bookings.csv'), index=False)

def load_reviews() -> pd.DataFrame:
    """Load reviews data."""
    ensure_data_files()
    return pd.read_csv(os.path.join(DATA_DIR, 'reviews.csv'))

def save_reviews(df: pd.DataFrame):
    """Save reviews data."""
    df.to_csv(os.path.join(DATA_DIR, 'reviews.csv'), index=False)

def get_user_by_email(email: str) -> Optional[Dict]:
    """Get user by email."""
    df = load_users()
    user = df[df['email'] == email]
    if not user.empty:
        return user.iloc[0].to_dict()
    return None

def get_user_by_id(user_id: str) -> Optional[Dict]:
    """Get user by ID."""
    df = load_users()
    user = df[df['user_id'] == user_id]
    if not user.empty:
        return user.iloc[0].to_dict()
    return None

def create_user(name: str, email: str, password: str, user_type: str, phone: str, location: str) -> str:
    """Create a new user."""
    df = load_users()
    user_id = f"U{len(df) + 1:04d}"
    new_user = {
        'user_id': user_id,
        'name': name,
        'email': email,
        'password': password,
        'user_type': user_type,
        'phone': phone,
        'location': location,
        'rating': 0.0,
        'total_reviews': 0,
        'joined_date': datetime.now().strftime('%Y-%m-%d')
    }
    df = pd.concat([df, pd.DataFrame([new_user])], ignore_index=True)
    save_users(df)
    return user_id

def get_clothes_by_owner(owner_id: str) -> pd.DataFrame:
    """Get all clothes listed by an owner."""
    df = load_clothes()
    return df[df['owner_id'] == owner_id]

def get_available_clothes(filters: Optional[Dict] = None) -> pd.DataFrame:
    """Get available clothes with optional filters."""
    df = load_clothes()
    df = df[df['status'] == 'available']
    
    if filters:
        if 'category' in filters and filters['category']:
            df = df[df['category'] == filters['category']]
        if 'size' in filters and filters['size']:
            df = df[df['size'] == filters['size']]
        if 'location' in filters and filters['location']:
            df = df[df['location'] == filters['location']]
        if 'max_price' in filters and filters['max_price']:
            df = df[df['price_per_day'] <= filters['max_price']]
    
    return df

def create_cloth_listing(owner_id: str, title: str, description: str, category: str, 
                        size: str, color: str, brand: str, price_per_day: float, 
                        deposit: float, location: str, images: str = "") -> str:
    """Create a new cloth listing."""
    df = load_clothes()
    cloth_id = f"C{len(df) + 1:04d}"
    new_cloth = {
        'cloth_id': cloth_id,
        'owner_id': owner_id,
        'title': title,
        'description': description,
        'category': category,
        'size': size,
        'color': color,
        'brand': brand,
        'price_per_day': price_per_day,
        'deposit': deposit,
        'location': location,
        'status': 'available',
        'images': images,
        'created_date': datetime.now().strftime('%Y-%m-%d'),
        'rating': 0.0,
        'total_reviews': 0
    }
    df = pd.concat([df, pd.DataFrame([new_cloth])], ignore_index=True)
    save_clothes(df)
    return cloth_id

def create_booking(cloth_id: str, renter_id: str, owner_id: str, 
                  start_date: str, end_date: str, total_days: int, total_price: float) -> str:
    """Create a new booking."""
    df = load_bookings()
    booking_id = f"B{len(df) + 1:04d}"
    new_booking = {
        'booking_id': booking_id,
        'cloth_id': cloth_id,
        'renter_id': renter_id,
        'owner_id': owner_id,
        'start_date': start_date,
        'end_date': end_date,
        'total_days': total_days,
        'total_price': total_price,
        'status': 'pending',
        'booking_date': datetime.now().strftime('%Y-%m-%d'),
        'washing_status': 'pending',
        'shipping_status': 'pending'
    }
    df = pd.concat([df, pd.DataFrame([new_booking])], ignore_index=True)
    save_bookings(df)
    return booking_id

def get_bookings_by_renter(renter_id: str) -> pd.DataFrame:
    """Get all bookings made by a renter."""
    df = load_bookings()
    return df[df['renter_id'] == renter_id]

def get_bookings_by_owner(owner_id: str) -> pd.DataFrame:
    """Get all bookings for an owner's clothes."""
    df = load_bookings()
    return df[df['owner_id'] == owner_id]

def get_cloth_by_id(cloth_id: str) -> Optional[Dict]:
    """Get cloth details by ID."""
    df = load_clothes()
    cloth = df[df['cloth_id'] == cloth_id]
    if not cloth.empty:
        return cloth.iloc[0].to_dict()
    return None

def update_booking_status(booking_id: str, status: str):
    """Update booking status."""
    df = load_bookings()
    df.loc[df['booking_id'] == booking_id, 'status'] = status
    save_bookings(df)

def update_cloth_status(cloth_id: str, status: str):
    """Update cloth status."""
    df = load_clothes()
    df.loc[df['cloth_id'] == cloth_id, 'status'] = status
    save_clothes(df)
