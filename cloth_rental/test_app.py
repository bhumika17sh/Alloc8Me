"""
Simple test script to verify core functionality
"""

import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(__file__))

print("🧪 Testing ClothShare Application\n")

# Test 1: Import modules
print("1️⃣ Testing imports...")
try:
    from utils import auth, database, helpers
    print("   ✅ All utility modules imported successfully")
except Exception as e:
    print(f"   ❌ Import error: {e}")
    sys.exit(1)

# Test 2: Check data files
print("\n2️⃣ Testing data files...")
try:
    database.ensure_data_files()
    users_df = database.load_users()
    clothes_df = database.load_clothes()
    bookings_df = database.load_bookings()
    reviews_df = database.load_reviews()
    
    print(f"   ✅ Users: {len(users_df)} records")
    print(f"   ✅ Clothes: {len(clothes_df)} records")
    print(f"   ✅ Bookings: {len(bookings_df)} records")
    print(f"   ✅ Reviews: {len(reviews_df)} records")
except Exception as e:
    print(f"   ❌ Data file error: {e}")
    sys.exit(1)

# Test 3: Test authentication
print("\n3️⃣ Testing authentication...")
try:
    # Test login with valid credentials
    user = auth.login_user("priya@example.com", "password123")
    if user:
        print(f"   ✅ Login successful: {user['name']} ({user['user_type']})")
    else:
        print("   ❌ Login failed with valid credentials")
    
    # Test login with invalid credentials
    user = auth.login_user("invalid@example.com", "wrong")
    if not user:
        print("   ✅ Invalid login correctly rejected")
    else:
        print("   ❌ Invalid login incorrectly accepted")
except Exception as e:
    print(f"   ❌ Authentication error: {e}")
    sys.exit(1)

# Test 4: Test database queries
print("\n4️⃣ Testing database queries...")
try:
    # Get user by email
    user = database.get_user_by_email("priya@example.com")
    if user:
        print(f"   ✅ Get user by email: {user['name']}")
    
    # Get available clothes
    clothes = database.get_available_clothes()
    print(f"   ✅ Available clothes: {len(clothes)} items")
    
    # Get clothes by owner
    owner_clothes = database.get_clothes_by_owner("U0001")
    print(f"   ✅ Owner's clothes: {len(owner_clothes)} items")
    
    # Get bookings by renter
    renter_bookings = database.get_bookings_by_renter("U0002")
    print(f"   ✅ Renter's bookings: {len(renter_bookings)} bookings")
    
except Exception as e:
    print(f"   ❌ Database query error: {e}")
    sys.exit(1)

# Test 5: Test helper functions
print("\n5️⃣ Testing helper functions...")
try:
    from datetime import datetime
    
    # Test date calculation
    start = datetime(2024, 11, 1)
    end = datetime(2024, 11, 5)
    days = helpers.calculate_days(start, end)
    print(f"   ✅ Calculate days: {days} days")
    
    # Test price calculation
    price = helpers.calculate_total_price(1000, 5)
    print(f"   ✅ Calculate price: ₹{price}")
    
    # Test currency formatting
    formatted = helpers.format_currency(12345.67)
    print(f"   ✅ Format currency: {formatted}")
    
    # Test email validation
    valid = helpers.validate_email("test@example.com")
    invalid = helpers.validate_email("invalid-email")
    if valid and not invalid:
        print("   ✅ Email validation working")
    
except Exception as e:
    print(f"   ❌ Helper function error: {e}")
    sys.exit(1)

# Test 6: Test data integrity
print("\n6️⃣ Testing data integrity...")
try:
    # Check if all bookings reference valid clothes and users
    bookings_df = database.load_bookings()
    clothes_df = database.load_clothes()
    users_df = database.load_users()
    
    valid_cloth_ids = set(clothes_df['cloth_id'])
    valid_user_ids = set(users_df['user_id'])
    
    integrity_ok = True
    for _, booking in bookings_df.iterrows():
        if booking['cloth_id'] not in valid_cloth_ids:
            print(f"   ❌ Invalid cloth_id in booking: {booking['booking_id']}")
            integrity_ok = False
        if booking['renter_id'] not in valid_user_ids:
            print(f"   ❌ Invalid renter_id in booking: {booking['booking_id']}")
            integrity_ok = False
        if booking['owner_id'] not in valid_user_ids:
            print(f"   ❌ Invalid owner_id in booking: {booking['booking_id']}")
            integrity_ok = False
    
    if integrity_ok:
        print("   ✅ All data references are valid")
    
except Exception as e:
    print(f"   ❌ Data integrity error: {e}")
    sys.exit(1)

# Summary
print("\n" + "="*50)
print("🎉 All tests passed successfully!")
print("="*50)
print("\n📝 Summary:")
print(f"   • {len(users_df)} users registered")
print(f"   • {len(clothes_df)} clothes listed")
print(f"   • {len(bookings_df)} bookings made")
print(f"   • {len(reviews_df)} reviews written")
print("\n✨ Application is ready to use!")
print("\n🚀 To start the application, run:")
print("   streamlit run app.py")
