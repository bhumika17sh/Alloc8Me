"""
Helper utility functions for cloth rental application.
"""

from datetime import datetime, timedelta
from typing import List, Dict
import streamlit as st

# Categories and sizes
CATEGORIES = [
    "Formal Wear",
    "Casual Wear",
    "Party Wear",
    "Traditional Wear",
    "Wedding Wear",
    "Sports Wear",
    "Accessories"
]

SIZES = ["XS", "S", "M", "L", "XL", "XXL", "XXXL", "Free Size"]

BOOKING_STATUS = {
    'pending': '🟡 Pending',
    'confirmed': '🟢 Confirmed',
    'active': '🔵 Active',
    'completed': '✅ Completed',
    'cancelled': '🔴 Cancelled'
}

WASHING_STATUS = {
    'pending': '⏳ Pending',
    'in_progress': '🧺 Washing',
    'completed': '✨ Clean'
}

SHIPPING_STATUS = {
    'pending': '📦 Pending',
    'shipped_to_renter': '🚚 Shipped to Renter',
    'delivered_to_renter': '✅ Delivered',
    'returned': '↩️ Returned',
    'delivered_to_owner': '🏠 Back to Owner'
}

def calculate_days(start_date: datetime, end_date: datetime) -> int:
    """Calculate number of days between two dates."""
    return (end_date - start_date).days + 1

def calculate_total_price(price_per_day: float, days: int) -> float:
    """Calculate total rental price."""
    return price_per_day * days

def format_currency(amount: float) -> str:
    """Format amount as currency."""
    return f"₹{amount:,.2f}"

def format_date(date_str: str) -> str:
    """Format date string for display."""
    try:
        date_obj = datetime.strptime(date_str, '%Y-%m-%d')
        return date_obj.strftime('%d %b %Y')
    except:
        return date_str

def get_status_badge(status: str, status_dict: Dict) -> str:
    """Get status badge with emoji."""
    return status_dict.get(status, status)

def display_rating(rating: float, total_reviews: int = 0):
    """Display rating with stars."""
    if total_reviews == 0:
        return "⭐ No reviews yet"
    stars = "⭐" * int(rating)
    return f"{stars} {rating:.1f} ({total_reviews} reviews)"

def validate_email(email: str) -> bool:
    """Validate email format."""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_phone(phone: str) -> bool:
    """Validate phone number format."""
    import re
    pattern = r'^[6-9]\d{9}$'
    return re.match(pattern, phone) is not None

def show_success(message: str):
    """Show success message."""
    st.success(f"✅ {message}")

def show_error(message: str):
    """Show error message."""
    st.error(f"❌ {message}")

def show_info(message: str):
    """Show info message."""
    st.info(f"ℹ️ {message}")

def show_warning(message: str):
    """Show warning message."""
    st.warning(f"⚠️ {message}")

def create_cloth_card(cloth: Dict, show_owner: bool = True):
    """Create a cloth display card."""
    col1, col2 = st.columns([1, 2])
    
    with col1:
        # Placeholder for image
        st.image("https://via.placeholder.com/300x400?text=Cloth+Image", use_container_width=True)
    
    with col2:
        st.subheader(cloth['title'])
        st.write(f"**Category:** {cloth['category']}")
        st.write(f"**Size:** {cloth['size']}")
        st.write(f"**Color:** {cloth['color']}")
        st.write(f"**Brand:** {cloth['brand']}")
        st.write(f"**Location:** {cloth['location']}")
        st.write(f"**Price:** {format_currency(cloth['price_per_day'])}/day")
        st.write(f"**Deposit:** {format_currency(cloth['deposit'])}")
        
        if show_owner:
            st.write(display_rating(cloth.get('rating', 0), cloth.get('total_reviews', 0)))

def get_date_range_input(key_prefix: str = ""):
    """Get date range input from user."""
    col1, col2 = st.columns(2)
    
    with col1:
        start_date = st.date_input(
            "Start Date",
            min_value=datetime.now().date(),
            key=f"{key_prefix}_start_date"
        )
    
    with col2:
        end_date = st.date_input(
            "End Date",
            min_value=datetime.now().date(),
            key=f"{key_prefix}_end_date"
        )
    
    return start_date, end_date

def show_booking_summary(cloth: Dict, start_date: datetime, end_date: datetime):
    """Display booking summary."""
    days = calculate_days(start_date, end_date)
    total_price = calculate_total_price(cloth['price_per_day'], days)
    
    st.write("### Booking Summary")
    st.write(f"**Item:** {cloth['title']}")
    st.write(f"**Rental Period:** {format_date(str(start_date))} to {format_date(str(end_date))}")
    st.write(f"**Number of Days:** {days}")
    st.write(f"**Price per Day:** {format_currency(cloth['price_per_day'])}")
    st.write(f"**Rental Cost:** {format_currency(total_price)}")
    st.write(f"**Deposit:** {format_currency(cloth['deposit'])}")
    st.write(f"**Total Amount:** {format_currency(total_price + cloth['deposit'])}")
    st.info("Note: Deposit will be refunded after the item is returned in good condition.")
