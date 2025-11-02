"""
My Rentals Page - For renters to view their bookings
"""

import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from utils.database import get_bookings_by_renter, get_cloth_by_id, get_user_by_id
from utils.auth import get_current_user, require_login
from utils.helpers import (
    format_currency, format_date, get_status_badge, 
    BOOKING_STATUS, WASHING_STATUS, SHIPPING_STATUS
)

def show():
    """Display my rentals page."""
    require_login()
    
    current_user = get_current_user()
    
    st.markdown("## 🎫 My Rentals")
    
    # Get bookings
    bookings_df = get_bookings_by_renter(current_user['user_id'])
    
    if bookings_df.empty:
        st.info("You haven't made any bookings yet. Browse clothes to start renting!")
        if st.button("🔍 Browse Clothes"):
            st.session_state.page = 'browse'
            st.rerun()
        return
    
    # Tabs for different booking statuses
    tab1, tab2, tab3, tab4 = st.tabs(["🔵 Active", "🟡 Pending", "✅ Completed", "📋 All"])
    
    with tab1:
        show_bookings(bookings_df[bookings_df['status'].isin(['confirmed', 'active'])], "active")
    
    with tab2:
        show_bookings(bookings_df[bookings_df['status'] == 'pending'], "pending")
    
    with tab3:
        show_bookings(bookings_df[bookings_df['status'] == 'completed'], "completed")
    
    with tab4:
        show_bookings(bookings_df, "all")

def show_bookings(bookings_df, tab_type):
    """Display bookings in a tab."""
    if bookings_df.empty:
        st.info(f"No {tab_type} bookings found.")
        return
    
    st.write(f"**Total: {len(bookings_df)} booking(s)**")
    
    for idx, booking in bookings_df.iterrows():
        cloth = get_cloth_by_id(booking['cloth_id'])
        owner = get_user_by_id(booking['owner_id'])
        
        if not cloth or not owner:
            continue
        
        with st.expander(f"📦 {cloth['title']} - {get_status_badge(booking['status'], BOOKING_STATUS)}"):
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.image("https://via.placeholder.com/300x400?text=Cloth+Image", use_container_width=True)
            
            with col2:
                st.markdown(f"### {cloth['title']}")
                st.write(f"**Booking ID:** {booking['booking_id']}")
                st.write(f"**Status:** {get_status_badge(booking['status'], BOOKING_STATUS)}")
                
                st.markdown("#### 📅 Rental Period")
                st.write(f"**From:** {format_date(booking['start_date'])}")
                st.write(f"**To:** {format_date(booking['end_date'])}")
                st.write(f"**Duration:** {booking['total_days']} days")
                
                st.markdown("#### 💰 Payment")
                st.write(f"**Total Amount:** {format_currency(booking['total_price'])}")
                st.write(f"**Booking Date:** {format_date(booking['booking_date'])}")
                
                st.markdown("#### 👤 Owner")
                st.write(f"**Name:** {owner['name']}")
                st.write(f"**Location:** {owner['location']}")
                st.write(f"**Contact:** {owner['phone']}")
                
                st.markdown("#### 📦 Logistics")
                col_a, col_b = st.columns(2)
                with col_a:
                    st.write(f"**Washing:** {get_status_badge(booking['washing_status'], WASHING_STATUS)}")
                with col_b:
                    st.write(f"**Shipping:** {get_status_badge(booking['shipping_status'], SHIPPING_STATUS)}")
                
                # Action buttons based on status
                if booking['status'] == 'pending':
                    st.info("⏳ Waiting for owner confirmation")
                elif booking['status'] == 'confirmed':
                    st.success("✅ Booking confirmed! Item will be shipped soon.")
                elif booking['status'] == 'active':
                    st.info("🎉 Enjoy your rental! Please return by the end date.")
                elif booking['status'] == 'completed':
                    st.success("✅ Rental completed. Thank you!")
                    if st.button(f"⭐ Rate & Review", key=f"review_{booking['booking_id']}"):
                        st.info("Review feature coming soon!")
