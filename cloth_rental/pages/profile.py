"""
Profile Page - User profile management
"""

import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from utils.auth import get_current_user, require_login
from utils.helpers import display_rating, format_date
from utils.database import get_bookings_by_renter, get_bookings_by_owner, get_clothes_by_owner

def show():
    """Display profile page."""
    require_login()
    
    current_user = get_current_user()
    
    st.markdown("## 👤 My Profile")
    
    # Profile header
    col1, col2 = st.columns([1, 3])
    
    with col1:
        st.image("https://via.placeholder.com/200x200?text=Profile", use_container_width=True)
    
    with col2:
        st.markdown(f"### {current_user['name']}")
        st.write(f"**Email:** {current_user['email']}")
        st.write(f"**Phone:** {current_user['phone']}")
        st.write(f"**Location:** {current_user['location']}")
        st.write(f"**User Type:** {current_user['user_type'].title()}")
        st.write(f"**Member Since:** {format_date(current_user['joined_date'])}")
        st.write(display_rating(current_user.get('rating', 0), current_user.get('total_reviews', 0)))
    
    st.markdown("---")
    
    # Statistics
    st.markdown("### 📊 My Statistics")
    
    if current_user['user_type'] in ['renter', 'both']:
        rentals_df = get_bookings_by_renter(current_user['user_id'])
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Rentals", len(rentals_df))
        with col2:
            active_rentals = len(rentals_df[rentals_df['status'].isin(['confirmed', 'active'])])
            st.metric("Active Rentals", active_rentals)
        with col3:
            completed_rentals = len(rentals_df[rentals_df['status'] == 'completed'])
            st.metric("Completed Rentals", completed_rentals)
    
    if current_user['user_type'] in ['owner', 'both']:
        clothes_df = get_clothes_by_owner(current_user['user_id'])
        bookings_df = get_bookings_by_owner(current_user['user_id'])
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Listings", len(clothes_df))
        with col2:
            st.metric("Total Bookings", len(bookings_df))
        with col3:
            total_earnings = bookings_df[bookings_df['status'].isin(['completed', 'active'])]['total_price'].sum()
            st.metric("Total Earnings", f"₹{total_earnings:,.2f}")
    
    st.markdown("---")
    
    # Edit profile section
    st.markdown("### ✏️ Edit Profile")
    
    with st.form("edit_profile_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("Name", value=current_user['name'])
            phone = st.text_input("Phone", value=current_user['phone'])
        
        with col2:
            location = st.text_input("Location", value=current_user['location'])
            user_type = st.selectbox(
                "User Type",
                ["renter", "owner", "both"],
                index=["renter", "owner", "both"].index(current_user['user_type'])
            )
        
        submit = st.form_submit_button("Update Profile", use_container_width=True)
        
        if submit:
            st.info("Profile update feature coming soon!")
    
    st.markdown("---")
    
    # Account settings
    st.markdown("### ⚙️ Account Settings")
    
    with st.expander("🔒 Change Password"):
        with st.form("change_password_form"):
            current_password = st.text_input("Current Password", type="password")
            new_password = st.text_input("New Password", type="password")
            confirm_password = st.text_input("Confirm New Password", type="password")
            
            submit_pwd = st.form_submit_button("Change Password")
            
            if submit_pwd:
                st.info("Password change feature coming soon!")
    
    with st.expander("🔔 Notification Preferences"):
        st.checkbox("Email notifications for new bookings", value=True)
        st.checkbox("SMS notifications for booking updates", value=True)
        st.checkbox("Marketing emails", value=False)
        
        if st.button("Save Preferences"):
            st.success("Preferences saved!")
    
    with st.expander("❌ Delete Account"):
        st.warning("⚠️ This action cannot be undone!")
        st.write("Deleting your account will:")
        st.write("- Remove all your listings")
        st.write("- Cancel all pending bookings")
        st.write("- Delete your profile permanently")
        
        confirm_delete = st.text_input("Type 'DELETE' to confirm")
        
        if st.button("Delete My Account", type="primary"):
            if confirm_delete == "DELETE":
                st.error("Account deletion feature coming soon!")
            else:
                st.warning("Please type 'DELETE' to confirm")
