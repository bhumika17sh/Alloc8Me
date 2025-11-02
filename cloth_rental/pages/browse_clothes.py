"""
Browse Clothes Page
"""

import streamlit as st
import sys
import os
from datetime import datetime

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from utils.database import get_available_clothes, get_cloth_by_id, get_user_by_id, create_booking
from utils.auth import get_current_user
from utils.helpers import (
    CATEGORIES, SIZES, format_currency, display_rating, 
    show_success, show_error, calculate_days, calculate_total_price,
    get_date_range_input, show_booking_summary
)

def show():
    """Display browse clothes page."""
    st.markdown("## 🔍 Browse Available Clothes")
    
    # Filters
    with st.expander("🎯 Filters", expanded=True):
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            category_filter = st.selectbox("Category", ["All"] + CATEGORIES)
        
        with col2:
            size_filter = st.selectbox("Size", ["All"] + SIZES)
        
        with col3:
            location_filter = st.text_input("Location")
        
        with col4:
            max_price = st.number_input("Max Price/Day", min_value=0, value=5000, step=100)
    
    # Build filters
    filters = {}
    if category_filter != "All":
        filters['category'] = category_filter
    if size_filter != "All":
        filters['size'] = size_filter
    if location_filter:
        filters['location'] = location_filter
    if max_price > 0:
        filters['max_price'] = max_price
    
    # Get clothes
    clothes_df = get_available_clothes(filters)
    
    if clothes_df.empty:
        st.info("No clothes found matching your filters. Try adjusting your search criteria.")
        return
    
    st.markdown(f"### Found {len(clothes_df)} items")
    
    # Display clothes in grid
    cols_per_row = 3
    for idx in range(0, len(clothes_df), cols_per_row):
        cols = st.columns(cols_per_row)
        
        for col_idx, col in enumerate(cols):
            cloth_idx = idx + col_idx
            if cloth_idx < len(clothes_df):
                cloth = clothes_df.iloc[cloth_idx].to_dict()
                
                with col:
                    with st.container():
                        # Image placeholder
                        st.image("https://via.placeholder.com/300x400?text=Cloth+Image", use_container_width=True)
                        
                        st.markdown(f"**{cloth['title']}**")
                        st.caption(f"{cloth['category']} • {cloth['size']}")
                        st.write(f"💰 {format_currency(cloth['price_per_day'])}/day")
                        st.write(f"📍 {cloth['location']}")
                        st.write(display_rating(cloth.get('rating', 0), cloth.get('total_reviews', 0)))
                        
                        if st.button("View Details", key=f"view_{cloth['cloth_id']}", use_container_width=True):
                            st.session_state.selected_cloth = cloth['cloth_id']
                            st.session_state.show_details = True
                            st.rerun()
    
    # Show details modal
    if st.session_state.get('show_details', False):
        show_cloth_details(st.session_state.selected_cloth)

def show_cloth_details(cloth_id: str):
    """Show detailed view of a cloth item."""
    cloth = get_cloth_by_id(cloth_id)
    if not cloth:
        show_error("Cloth not found")
        return
    
    owner = get_user_by_id(cloth['owner_id'])
    
    st.markdown("---")
    st.markdown("## 👗 Cloth Details")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image("https://via.placeholder.com/400x600?text=Cloth+Image", use_container_width=True)
        
        # Owner info
        st.markdown("### 👤 Owner Information")
        st.write(f"**Name:** {owner['name']}")
        st.write(f"**Location:** {owner['location']}")
        st.write(display_rating(owner.get('rating', 0), owner.get('total_reviews', 0)))
    
    with col2:
        st.markdown(f"### {cloth['title']}")
        st.write(cloth['description'])
        
        st.markdown("#### 📋 Details")
        col_a, col_b = st.columns(2)
        with col_a:
            st.write(f"**Category:** {cloth['category']}")
            st.write(f"**Size:** {cloth['size']}")
            st.write(f"**Color:** {cloth['color']}")
        with col_b:
            st.write(f"**Brand:** {cloth['brand']}")
            st.write(f"**Location:** {cloth['location']}")
            st.write(display_rating(cloth.get('rating', 0), cloth.get('total_reviews', 0)))
        
        st.markdown("#### 💰 Pricing")
        st.write(f"**Rental Price:** {format_currency(cloth['price_per_day'])}/day")
        st.write(f"**Security Deposit:** {format_currency(cloth['deposit'])}")
        st.info("Deposit is fully refundable upon return in good condition")
        
        # Booking section
        current_user = get_current_user()
        if current_user and current_user['user_type'] in ['renter', 'both']:
            st.markdown("---")
            st.markdown("### 📅 Book This Item")
            
            with st.form("booking_form"):
                start_date, end_date = get_date_range_input("booking")
                
                if start_date and end_date:
                    if end_date < start_date:
                        st.error("End date must be after start date")
                    else:
                        days = calculate_days(start_date, end_date)
                        total_price = calculate_total_price(cloth['price_per_day'], days)
                        
                        st.write(f"**Rental Days:** {days}")
                        st.write(f"**Rental Cost:** {format_currency(total_price)}")
                        st.write(f"**Deposit:** {format_currency(cloth['deposit'])}")
                        st.write(f"**Total:** {format_currency(total_price + cloth['deposit'])}")
                
                submit = st.form_submit_button("Confirm Booking", use_container_width=True)
                
                if submit:
                    if end_date < start_date:
                        show_error("Invalid date range")
                    else:
                        days = calculate_days(start_date, end_date)
                        total_price = calculate_total_price(cloth['price_per_day'], days)
                        
                        booking_id = create_booking(
                            cloth_id=cloth['cloth_id'],
                            renter_id=current_user['user_id'],
                            owner_id=cloth['owner_id'],
                            start_date=str(start_date),
                            end_date=str(end_date),
                            total_days=days,
                            total_price=total_price
                        )
                        
                        show_success(f"Booking confirmed! Booking ID: {booking_id}")
                        st.balloons()
                        st.session_state.show_details = False
                        st.rerun()
        else:
            st.info("Please login as a renter to book this item")
        
        if st.button("← Back to Browse", use_container_width=True):
            st.session_state.show_details = False
            st.rerun()
