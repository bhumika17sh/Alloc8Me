"""
My Listings Page - For owners to manage their cloth listings
"""

import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from utils.database import get_clothes_by_owner, get_bookings_by_owner, get_user_by_id, update_cloth_status
from utils.auth import get_current_user, require_login
from utils.helpers import (
    format_currency, format_date, display_rating,
    get_status_badge, BOOKING_STATUS
)

def show():
    """Display my listings page."""
    require_login()
    
    current_user = get_current_user()
    
    if current_user['user_type'] not in ['owner', 'both']:
        st.warning("Only owners can view listings. Please update your profile.")
        return
    
    st.markdown("## 📋 My Listings")
    
    # Get listings
    clothes_df = get_clothes_by_owner(current_user['user_id'])
    bookings_df = get_bookings_by_owner(current_user['user_id'])
    
    # Stats
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Listings", len(clothes_df))
    
    with col2:
        available = len(clothes_df[clothes_df['status'] == 'available'])
        st.metric("Available", available)
    
    with col3:
        st.metric("Total Bookings", len(bookings_df))
    
    with col4:
        total_earnings = bookings_df[bookings_df['status'].isin(['completed', 'active'])]['total_price'].sum()
        st.metric("Total Earnings", format_currency(total_earnings))
    
    st.markdown("---")
    
    # Tabs
    tab1, tab2 = st.tabs(["👗 My Clothes", "📦 Booking Requests"])
    
    with tab1:
        show_listings(clothes_df)
    
    with tab2:
        show_booking_requests(bookings_df)

def show_listings(clothes_df):
    """Display cloth listings."""
    if clothes_df.empty:
        st.info("You haven't listed any clothes yet.")
        if st.button("➕ List Your First Cloth"):
            st.session_state.page = 'list'
            st.rerun()
        return
    
    for idx, cloth in clothes_df.iterrows():
        with st.expander(f"👗 {cloth['title']} - {cloth['status'].upper()}"):
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.image("https://via.placeholder.com/300x400?text=Cloth+Image", use_container_width=True)
            
            with col2:
                st.markdown(f"### {cloth['title']}")
                st.write(f"**ID:** {cloth['cloth_id']}")
                st.write(f"**Status:** {cloth['status'].upper()}")
                
                col_a, col_b = st.columns(2)
                with col_a:
                    st.write(f"**Category:** {cloth['category']}")
                    st.write(f"**Size:** {cloth['size']}")
                    st.write(f"**Color:** {cloth['color']}")
                    st.write(f"**Brand:** {cloth['brand']}")
                with col_b:
                    st.write(f"**Price:** {format_currency(cloth['price_per_day'])}/day")
                    st.write(f"**Deposit:** {format_currency(cloth['deposit'])}")
                    st.write(f"**Location:** {cloth['location']}")
                    st.write(display_rating(cloth.get('rating', 0), cloth.get('total_reviews', 0)))
                
                st.write(f"**Description:** {cloth['description']}")
                st.write(f"**Listed on:** {format_date(cloth['created_date'])}")
                
                # Actions
                col_x, col_y, col_z = st.columns(3)
                with col_x:
                    if cloth['status'] == 'available':
                        if st.button("🔒 Mark Unavailable", key=f"unavail_{cloth['cloth_id']}"):
                            update_cloth_status(cloth['cloth_id'], 'unavailable')
                            st.success("Status updated!")
                            st.rerun()
                    else:
                        if st.button("✅ Mark Available", key=f"avail_{cloth['cloth_id']}"):
                            update_cloth_status(cloth['cloth_id'], 'available')
                            st.success("Status updated!")
                            st.rerun()
                
                with col_y:
                    if st.button("✏️ Edit", key=f"edit_{cloth['cloth_id']}"):
                        st.info("Edit feature coming soon!")
                
                with col_z:
                    if st.button("🗑️ Delete", key=f"delete_{cloth['cloth_id']}"):
                        st.warning("Delete feature coming soon!")

def show_booking_requests(bookings_df):
    """Display booking requests."""
    if bookings_df.empty:
        st.info("No booking requests yet.")
        return
    
    # Filter tabs
    tab_a, tab_b, tab_c = st.tabs(["🟡 Pending", "🔵 Active", "📋 All"])
    
    with tab_a:
        show_bookings(bookings_df[bookings_df['status'] == 'pending'])
    
    with tab_b:
        show_bookings(bookings_df[bookings_df['status'].isin(['confirmed', 'active'])])
    
    with tab_c:
        show_bookings(bookings_df)

def show_bookings(bookings_df):
    """Display bookings."""
    if bookings_df.empty:
        st.info("No bookings in this category.")
        return
    
    for idx, booking in bookings_df.iterrows():
        from utils.database import get_cloth_by_id
        cloth = get_cloth_by_id(booking['cloth_id'])
        renter = get_user_by_id(booking['renter_id'])
        
        if not cloth or not renter:
            continue
        
        with st.expander(f"📦 {cloth['title']} - {get_status_badge(booking['status'], BOOKING_STATUS)}"):
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.image("https://via.placeholder.com/300x400?text=Cloth+Image", use_container_width=True)
            
            with col2:
                st.markdown(f"### {cloth['title']}")
                st.write(f"**Booking ID:** {booking['booking_id']}")
                st.write(f"**Status:** {get_status_badge(booking['status'], BOOKING_STATUS)}")
                
                st.markdown("#### 👤 Renter")
                st.write(f"**Name:** {renter['name']}")
                st.write(f"**Email:** {renter['email']}")
                st.write(f"**Phone:** {renter['phone']}")
                st.write(f"**Location:** {renter['location']}")
                
                st.markdown("#### 📅 Rental Period")
                st.write(f"**From:** {format_date(booking['start_date'])}")
                st.write(f"**To:** {format_date(booking['end_date'])}")
                st.write(f"**Duration:** {booking['total_days']} days")
                
                st.markdown("#### 💰 Payment")
                st.write(f"**Total Amount:** {format_currency(booking['total_price'])}")
                st.write(f"**Your Earnings:** {format_currency(booking['total_price'] * 0.85)}")
                st.caption("(Platform fee: 15%)")
                
                # Actions
                if booking['status'] == 'pending':
                    col_a, col_b = st.columns(2)
                    with col_a:
                        if st.button("✅ Accept", key=f"accept_{booking['booking_id']}"):
                            from utils.database import update_booking_status
                            update_booking_status(booking['booking_id'], 'confirmed')
                            st.success("Booking accepted!")
                            st.rerun()
                    with col_b:
                        if st.button("❌ Decline", key=f"decline_{booking['booking_id']}"):
                            from utils.database import update_booking_status
                            update_booking_status(booking['booking_id'], 'cancelled')
                            st.info("Booking declined")
                            st.rerun()
