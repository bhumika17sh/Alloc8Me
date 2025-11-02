"""
ClothShare - Cloth Rental Marketplace
Main application file
"""

import streamlit as st
import sys
import os

# Add utils to path
sys.path.append(os.path.dirname(__file__))

from utils.auth import init_session_state, is_logged_in, get_current_user, login_user, register_user, logout
from utils.database import ensure_data_files
from utils.helpers import show_success, show_error, validate_email, validate_phone

# Page configuration
st.set_page_config(
    page_title="ClothShare - Rent & Share Fashion",
    page_icon="👗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .feature-card {
        padding: 1.5rem;
        border-radius: 10px;
        background: #f8f9fa;
        margin: 1rem 0;
        border-left: 4px solid #667eea;
    }
    .stat-card {
        text-align: center;
        padding: 1.5rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin: 0.5rem;
    }
    .btn-primary {
        background: #667eea;
        color: white;
        padding: 0.5rem 2rem;
        border-radius: 5px;
        text-decoration: none;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize
init_session_state()
ensure_data_files()

def show_home():
    """Display home page."""
    # Hero Section
    st.markdown("""
        <div class="main-header">
            <h1>👗 ClothShare</h1>
            <h3>Rent Fashion, Share Style, Save Money</h3>
            <p>Your sustainable fashion marketplace - Rent clothes you love, List clothes you don't wear</p>
        </div>
    """, unsafe_allow_html=True)
    
    # How it works
    st.markdown("## 🌟 How It Works")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div class="feature-card">
                <h3>👔 For Renters</h3>
                <p><strong>1.</strong> Browse amazing clothes</p>
                <p><strong>2.</strong> Book for your dates</p>
                <p><strong>3.</strong> We handle washing & delivery</p>
                <p><strong>4.</strong> Wear & return</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="feature-card">
                <h3>👗 For Owners</h3>
                <p><strong>1.</strong> List your unused clothes</p>
                <p><strong>2.</strong> Set your price</p>
                <p><strong>3.</strong> We manage everything</p>
                <p><strong>4.</strong> Earn money effortlessly</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="feature-card">
                <h3>🌍 Our Promise</h3>
                <p><strong>✓</strong> Professional washing</p>
                <p><strong>✓</strong> Secure shipping</p>
                <p><strong>✓</strong> Quality guarantee</p>
                <p><strong>✓</strong> Sustainable fashion</p>
            </div>
        """, unsafe_allow_html=True)
    
    # Categories
    st.markdown("## 🎯 Popular Categories")
    
    col1, col2, col3, col4 = st.columns(4)
    
    categories = [
        ("👔", "Formal Wear"),
        ("👗", "Party Wear"),
        ("🥻", "Traditional"),
        ("💍", "Wedding Wear")
    ]
    
    for col, (emoji, category) in zip([col1, col2, col3, col4], categories):
        with col:
            st.markdown(f"""
                <div class="stat-card">
                    <h1>{emoji}</h1>
                    <h4>{category}</h4>
                </div>
            """, unsafe_allow_html=True)
    
    # Call to action
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("### Ready to get started?")
        if not is_logged_in():
            st.info("👉 Please login or register from the sidebar to start renting or listing clothes!")
        else:
            st.success(f"👋 Welcome back, {get_current_user()['name']}!")

def show_login():
    """Display login form."""
    st.markdown("## 🔐 Login")
    
    with st.form("login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login", use_container_width=True)
        
        if submit:
            if not email or not password:
                show_error("Please fill in all fields")
            elif not validate_email(email):
                show_error("Please enter a valid email")
            else:
                user = login_user(email, password)
                if user:
                    st.session_state.logged_in = True
                    st.session_state.user = user
                    show_success(f"Welcome back, {user['name']}!")
                    st.rerun()
                else:
                    show_error("Invalid email or password")

def show_register():
    """Display registration form."""
    st.markdown("## 📝 Register")
    
    with st.form("register_form"):
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        phone = st.text_input("Phone Number")
        location = st.text_input("City/Location")
        user_type = st.selectbox("I want to", ["Rent Clothes", "List My Clothes", "Both"])
        
        submit = st.form_submit_button("Register", use_container_width=True)
        
        if submit:
            if not all([name, email, password, confirm_password, phone, location]):
                show_error("Please fill in all fields")
            elif not validate_email(email):
                show_error("Please enter a valid email")
            elif not validate_phone(phone):
                show_error("Please enter a valid 10-digit phone number")
            elif password != confirm_password:
                show_error("Passwords do not match")
            elif len(password) < 6:
                show_error("Password must be at least 6 characters")
            else:
                user_type_map = {
                    "Rent Clothes": "renter",
                    "List My Clothes": "owner",
                    "Both": "both"
                }
                success, result = register_user(name, email, password, user_type_map[user_type], phone, location)
                if success:
                    show_success("Registration successful! Please login.")
                    st.balloons()
                else:
                    show_error(result)

# Main app
def main():
    # Sidebar navigation
    with st.sidebar:
        st.markdown("### 👗 ClothShare")
        st.markdown("---")
        
        if not is_logged_in():
            page = st.radio("Navigation", ["🏠 Home", "🔐 Login", "📝 Register"])
            
            if page == "🏠 Home":
                show_home()
            elif page == "🔐 Login":
                show_login()
            elif page == "📝 Register":
                show_register()
        else:
            user = get_current_user()
            st.markdown(f"**Welcome, {user['name']}!**")
            st.markdown(f"📧 {user['email']}")
            st.markdown(f"📍 {user['location']}")
            st.markdown("---")
            
            # Navigation based on user type
            pages = ["🏠 Home", "🔍 Browse Clothes"]
            
            if user['user_type'] in ['owner', 'both']:
                pages.append("➕ List Cloth")
                pages.append("📋 My Listings")
            
            if user['user_type'] in ['renter', 'both']:
                pages.append("🎫 My Rentals")
            
            pages.extend(["👤 Profile", "🚪 Logout"])
            
            page = st.radio("Navigation", pages)
            
            if page == "🏠 Home":
                show_home()
            elif page == "🔍 Browse Clothes":
                from pages import browse_clothes
                browse_clothes.show()
            elif page == "➕ List Cloth":
                from pages import list_cloth
                list_cloth.show()
            elif page == "📋 My Listings":
                from pages import my_listings
                my_listings.show()
            elif page == "🎫 My Rentals":
                from pages import my_rentals
                my_rentals.show()
            elif page == "👤 Profile":
                from pages import profile
                profile.show()
            elif page == "🚪 Logout":
                logout()
                show_success("Logged out successfully!")
                st.rerun()

if __name__ == "__main__":
    main()
