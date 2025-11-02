"""
Simple verification script without external dependencies
"""

import os
import csv

print("🧪 Verifying ClothShare Setup\n")

# Check directory structure
print("1️⃣ Checking directory structure...")
required_dirs = ['pages', 'utils', 'data', 'assets/images']
for dir_path in required_dirs:
    full_path = os.path.join(os.path.dirname(__file__), dir_path)
    if os.path.exists(full_path):
        print(f"   ✅ {dir_path}/")
    else:
        print(f"   ❌ {dir_path}/ - MISSING")

# Check Python files
print("\n2️⃣ Checking Python files...")
required_files = [
    'app.py',
    'utils/auth.py',
    'utils/database.py',
    'utils/helpers.py',
    'pages/__init__.py',
    'pages/browse_clothes.py',
    'pages/list_cloth.py',
    'pages/my_rentals.py',
    'pages/my_listings.py',
    'pages/profile.py'
]

for file_path in required_files:
    full_path = os.path.join(os.path.dirname(__file__), file_path)
    if os.path.exists(full_path):
        size = os.path.getsize(full_path)
        print(f"   ✅ {file_path} ({size} bytes)")
    else:
        print(f"   ❌ {file_path} - MISSING")

# Check data files
print("\n3️⃣ Checking data files...")
data_files = ['users.csv', 'clothes.csv', 'bookings.csv', 'reviews.csv']

for file_name in data_files:
    file_path = os.path.join(os.path.dirname(__file__), 'data', file_name)
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            reader = csv.reader(f)
            rows = list(reader)
            print(f"   ✅ {file_name} ({len(rows)-1} records)")
    else:
        print(f"   ❌ {file_name} - MISSING")

# Check configuration files
print("\n4️⃣ Checking configuration files...")
config_files = ['requirements.txt', 'README.md', 'QUICKSTART.md']

for file_name in config_files:
    file_path = os.path.join(os.path.dirname(__file__), file_name)
    if os.path.exists(file_path):
        size = os.path.getsize(file_path)
        print(f"   ✅ {file_name} ({size} bytes)")
    else:
        print(f"   ❌ {file_name} - MISSING")

# Verify CSV data integrity
print("\n5️⃣ Verifying data integrity...")

def read_csv(filename):
    file_path = os.path.join(os.path.dirname(__file__), 'data', filename)
    with open(file_path, 'r') as f:
        reader = csv.DictReader(f)
        return list(reader)

try:
    users = read_csv('users.csv')
    clothes = read_csv('clothes.csv')
    bookings = read_csv('bookings.csv')
    
    user_ids = {u['user_id'] for u in users}
    cloth_ids = {c['cloth_id'] for c in clothes}
    
    # Check bookings reference valid users and clothes
    integrity_ok = True
    for booking in bookings:
        if booking['cloth_id'] not in cloth_ids:
            print(f"   ❌ Invalid cloth_id: {booking['cloth_id']}")
            integrity_ok = False
        if booking['renter_id'] not in user_ids:
            print(f"   ❌ Invalid renter_id: {booking['renter_id']}")
            integrity_ok = False
        if booking['owner_id'] not in user_ids:
            print(f"   ❌ Invalid owner_id: {booking['owner_id']}")
            integrity_ok = False
    
    if integrity_ok:
        print("   ✅ All data references are valid")
    
    # Check clothes reference valid owners
    for cloth in clothes:
        if cloth['owner_id'] not in user_ids:
            print(f"   ❌ Invalid owner_id in cloth: {cloth['cloth_id']}")
            integrity_ok = False
    
    if integrity_ok:
        print("   ✅ All cloth owners are valid users")
    
except Exception as e:
    print(f"   ❌ Error checking integrity: {e}")

# Summary
print("\n" + "="*60)
print("🎉 Setup Verification Complete!")
print("="*60)

print("\n📊 Data Summary:")
users = read_csv('users.csv')
clothes = read_csv('clothes.csv')
bookings = read_csv('bookings.csv')
reviews = read_csv('reviews.csv')

print(f"   • {len(users)} users")
print(f"   • {len(clothes)} clothes listed")
print(f"   • {len(bookings)} bookings")
print(f"   • {len(reviews)} reviews")

print("\n👥 Test Accounts (password: password123):")
for user in users:
    print(f"   • {user['email']} - {user['name']} ({user['user_type']})")

print("\n🚀 Next Steps:")
print("   1. Install dependencies: pip install -r requirements.txt")
print("   2. Run the app: streamlit run app.py")
print("   3. Open browser: http://localhost:8501")
print("\n📖 See QUICKSTART.md for detailed instructions")
