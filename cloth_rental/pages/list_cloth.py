"""
List Cloth Page - For owners to list their clothes
"""

import streamlit as st
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from utils.database import create_cloth_listing
from utils.auth import get_current_user, require_login
from utils.helpers import CATEGORIES, SIZES, show_success, show_error, format_currency

def show():
    """Display list cloth page."""
    require_login()
    
    current_user = get_current_user()
    
    if current_user['user_type'] not in ['owner', 'both']:
        st.warning("Only owners can list clothes. Please update your profile.")
        return
    
    st.markdown("## ➕ List Your Cloth")
    st.write("Fill in the details below to list your cloth for rent")
    
    with st.form("list_cloth_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            title = st.text_input("Title*", placeholder="e.g., Designer Wedding Lehenga")
            category = st.selectbox("Category*", CATEGORIES)
            size = st.selectbox("Size*", SIZES)
            color = st.text_input("Color*", placeholder="e.g., Red, Blue, Multi-color")
            brand = st.text_input("Brand*", placeholder="e.g., Sabyasachi, Zara")
        
        with col2:
            price_per_day = st.number_input("Rental Price per Day (₹)*", min_value=0, value=500, step=50)
            deposit = st.number_input("Security Deposit (₹)*", min_value=0, value=2000, step=100)
            location = st.text_input("Location*", value=current_user['location'])
            
            st.write("")
            st.write("")
            st.info(f"💰 Estimated earnings for 10 days: {format_currency(price_per_day * 10)}")
        
        description = st.text_area(
            "Description*",
            placeholder="Describe your cloth in detail - condition, material, occasion, special features, etc.",
            height=150
        )
        
        st.markdown("#### 📸 Images")
        st.info("Image upload feature coming soon! For now, a placeholder image will be used.")
        
        st.markdown("---")
        st.markdown("#### 📋 Terms & Conditions")
        
        terms = st.checkbox("I confirm that the item is in good condition and accurately described")
        agree = st.checkbox("I agree to ClothShare's terms of service and rental policies")
        
        submit = st.form_submit_button("List My Cloth", use_container_width=True)
        
        if submit:
            if not all([title, category, size, color, brand, price_per_day, location, description]):
                show_error("Please fill in all required fields marked with *")
            elif not terms or not agree:
                show_error("Please accept the terms and conditions")
            else:
                try:
                    cloth_id = create_cloth_listing(
                        owner_id=current_user['user_id'],
                        title=title,
                        description=description,
                        category=category,
                        size=size,
                        color=color,
                        brand=brand,
                        price_per_day=price_per_day,
                        deposit=deposit,
                        location=location,
                        images=""
                    )
                    
                    show_success(f"Cloth listed successfully! Listing ID: {cloth_id}")
                    st.balloons()
                    
                    # Show summary
                    st.markdown("### ✅ Listing Summary")
                    st.write(f"**Title:** {title}")
                    st.write(f"**Category:** {category}")
                    st.write(f"**Price:** {format_currency(price_per_day)}/day")
                    st.write(f"**Deposit:** {format_currency(deposit)}")
                    st.write(f"**Location:** {location}")
                    
                    st.info("Your listing is now live! Renters can now discover and book your item.")
                    
                except Exception as e:
                    show_error(f"Error creating listing: {str(e)}")
    
    # Tips section
    st.markdown("---")
    st.markdown("### 💡 Tips for a Great Listing")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        **📸 Photos**
        - Use clear, well-lit photos
        - Show multiple angles
        - Highlight special details
        """)
    
    with col2:
        st.markdown("""
        **📝 Description**
        - Be honest about condition
        - Mention material & care
        - Specify occasion suitability
        """)
    
    with col3:
        st.markdown("""
        **💰 Pricing**
        - Research similar items
        - Consider brand value
        - Factor in condition
        """)
