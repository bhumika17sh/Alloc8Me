"""
Initialize sample data for cloth rental application
"""

import pandas as pd
import os
from datetime import datetime, timedelta
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Create data directory
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
os.makedirs(DATA_DIR, exist_ok=True)

# Sample Users
users_data = [
    {
        'user_id': 'U0001',
        'name': 'Priya Sharma',
        'email': 'priya@example.com',
        'password': hash_password('password123'),
        'user_type': 'owner',
        'phone': '9876543210',
        'location': 'Mumbai',
        'rating': 4.8,
        'total_reviews': 15,
        'joined_date': '2024-01-15'
    },
    {
        'user_id': 'U0002',
        'name': 'Rahul Kumar',
        'email': 'rahul@example.com',
        'password': hash_password('password123'),
        'user_type': 'renter',
        'phone': '9876543211',
        'location': 'Delhi',
        'rating': 4.5,
        'total_reviews': 8,
        'joined_date': '2024-02-20'
    },
    {
        'user_id': 'U0003',
        'name': 'Ananya Patel',
        'email': 'ananya@example.com',
        'password': hash_password('password123'),
        'user_type': 'both',
        'phone': '9876543212',
        'location': 'Bangalore',
        'rating': 4.9,
        'total_reviews': 22,
        'joined_date': '2024-01-10'
    },
    {
        'user_id': 'U0004',
        'name': 'Vikram Singh',
        'email': 'vikram@example.com',
        'password': hash_password('password123'),
        'user_type': 'owner',
        'phone': '9876543213',
        'location': 'Jaipur',
        'rating': 4.7,
        'total_reviews': 12,
        'joined_date': '2024-03-05'
    },
    {
        'user_id': 'U0005',
        'name': 'Sneha Reddy',
        'email': 'sneha@example.com',
        'password': hash_password('password123'),
        'user_type': 'renter',
        'phone': '9876543214',
        'location': 'Hyderabad',
        'rating': 4.6,
        'total_reviews': 10,
        'joined_date': '2024-02-15'
    }
]

# Sample Clothes
clothes_data = [
    {
        'cloth_id': 'C0001',
        'owner_id': 'U0001',
        'title': 'Designer Bridal Lehenga - Red & Gold',
        'description': 'Stunning red and gold bridal lehenga by Sabyasachi. Heavy embroidery work with zari and sequins. Perfect for weddings. Worn only once, excellent condition.',
        'category': 'Wedding Wear',
        'size': 'M',
        'color': 'Red & Gold',
        'brand': 'Sabyasachi',
        'price_per_day': 3500,
        'deposit': 15000,
        'location': 'Mumbai',
        'status': 'available',
        'images': '',
        'created_date': '2024-10-01',
        'rating': 4.9,
        'total_reviews': 8
    },
    {
        'cloth_id': 'C0002',
        'owner_id': 'U0001',
        'title': 'Elegant Black Cocktail Dress',
        'description': 'Sophisticated black cocktail dress perfect for parties and formal events. Designer piece with beautiful draping. Size M, fits perfectly.',
        'category': 'Party Wear',
        'size': 'M',
        'color': 'Black',
        'brand': 'Zara',
        'price_per_day': 800,
        'deposit': 3000,
        'location': 'Mumbai',
        'status': 'available',
        'images': '',
        'created_date': '2024-10-05',
        'rating': 4.7,
        'total_reviews': 5
    },
    {
        'cloth_id': 'C0003',
        'owner_id': 'U0003',
        'title': 'Traditional Silk Saree - Kanjivaram',
        'description': 'Authentic Kanjivaram silk saree in royal blue with golden border. Traditional South Indian wedding saree. Comes with matching blouse piece.',
        'category': 'Traditional Wear',
        'size': 'Free Size',
        'color': 'Blue & Gold',
        'brand': 'Kanjivaram Silk',
        'price_per_day': 1500,
        'deposit': 8000,
        'location': 'Bangalore',
        'status': 'available',
        'images': '',
        'created_date': '2024-10-10',
        'rating': 5.0,
        'total_reviews': 12
    },
    {
        'cloth_id': 'C0004',
        'owner_id': 'U0004',
        'title': 'Royal Sherwani - Cream & Gold',
        'description': 'Luxurious cream colored sherwani with intricate gold embroidery. Perfect for grooms or wedding guests. Includes matching dupatta and mojari.',
        'category': 'Wedding Wear',
        'size': 'L',
        'color': 'Cream & Gold',
        'brand': 'Manyavar',
        'price_per_day': 2500,
        'deposit': 12000,
        'location': 'Jaipur',
        'status': 'available',
        'images': '',
        'created_date': '2024-10-12',
        'rating': 4.8,
        'total_reviews': 6
    },
    {
        'cloth_id': 'C0005',
        'owner_id': 'U0003',
        'title': 'Designer Anarkali Suit - Pink',
        'description': 'Beautiful pink Anarkali suit with mirror work and embroidery. Perfect for festivals and celebrations. Includes dupatta and churidar.',
        'category': 'Traditional Wear',
        'size': 'L',
        'color': 'Pink',
        'brand': 'Biba',
        'price_per_day': 600,
        'deposit': 2500,
        'location': 'Bangalore',
        'status': 'available',
        'images': '',
        'created_date': '2024-10-15',
        'rating': 4.6,
        'total_reviews': 4
    },
    {
        'cloth_id': 'C0006',
        'owner_id': 'U0004',
        'title': 'Formal Business Suit - Navy Blue',
        'description': 'Professional navy blue 3-piece suit. Perfect for corporate events, interviews, and business meetings. Dry cleaned and well maintained.',
        'category': 'Formal Wear',
        'size': 'L',
        'color': 'Navy Blue',
        'brand': 'Raymond',
        'price_per_day': 500,
        'deposit': 3000,
        'location': 'Jaipur',
        'status': 'available',
        'images': '',
        'created_date': '2024-10-18',
        'rating': 4.5,
        'total_reviews': 3
    },
    {
        'cloth_id': 'C0007',
        'owner_id': 'U0001',
        'title': 'Sequin Party Gown - Silver',
        'description': 'Glamorous silver sequin gown perfect for New Year parties and special occasions. Floor length with beautiful silhouette.',
        'category': 'Party Wear',
        'size': 'S',
        'color': 'Silver',
        'brand': 'Forever 21',
        'price_per_day': 1200,
        'deposit': 5000,
        'location': 'Mumbai',
        'status': 'available',
        'images': '',
        'created_date': '2024-10-20',
        'rating': 4.8,
        'total_reviews': 7
    },
    {
        'cloth_id': 'C0008',
        'owner_id': 'U0003',
        'title': 'Indo-Western Fusion Dress',
        'description': 'Trendy indo-western outfit combining traditional and modern elements. Perfect for cocktail parties and sangeet ceremonies.',
        'category': 'Party Wear',
        'size': 'M',
        'color': 'Maroon',
        'brand': 'W for Woman',
        'price_per_day': 900,
        'deposit': 4000,
        'location': 'Bangalore',
        'status': 'available',
        'images': '',
        'created_date': '2024-10-22',
        'rating': 4.7,
        'total_reviews': 5
    }
]

# Sample Bookings
bookings_data = [
    {
        'booking_id': 'B0001',
        'cloth_id': 'C0001',
        'renter_id': 'U0002',
        'owner_id': 'U0001',
        'start_date': '2024-11-15',
        'end_date': '2024-11-17',
        'total_days': 3,
        'total_price': 10500,
        'status': 'confirmed',
        'booking_date': '2024-10-25',
        'washing_status': 'completed',
        'shipping_status': 'pending'
    },
    {
        'booking_id': 'B0002',
        'cloth_id': 'C0003',
        'renter_id': 'U0005',
        'owner_id': 'U0003',
        'start_date': '2024-11-10',
        'end_date': '2024-11-12',
        'total_days': 3,
        'total_price': 4500,
        'status': 'active',
        'booking_date': '2024-10-20',
        'washing_status': 'completed',
        'shipping_status': 'delivered_to_renter'
    },
    {
        'booking_id': 'B0003',
        'cloth_id': 'C0004',
        'renter_id': 'U0002',
        'owner_id': 'U0004',
        'start_date': '2024-11-20',
        'end_date': '2024-11-22',
        'total_days': 3,
        'total_price': 7500,
        'status': 'pending',
        'booking_date': '2024-10-28',
        'washing_status': 'pending',
        'shipping_status': 'pending'
    },
    {
        'booking_id': 'B0004',
        'cloth_id': 'C0002',
        'renter_id': 'U0005',
        'owner_id': 'U0001',
        'start_date': '2024-10-15',
        'end_date': '2024-10-16',
        'total_days': 2,
        'total_price': 1600,
        'status': 'completed',
        'booking_date': '2024-10-10',
        'washing_status': 'completed',
        'shipping_status': 'delivered_to_owner'
    }
]

# Sample Reviews
reviews_data = [
    {
        'review_id': 'R0001',
        'booking_id': 'B0004',
        'cloth_id': 'C0002',
        'reviewer_id': 'U0005',
        'reviewee_id': 'U0001',
        'rating': 5,
        'comment': 'Beautiful dress! Perfect fit and excellent condition. Owner was very cooperative.',
        'review_date': '2024-10-17'
    },
    {
        'review_id': 'R0002',
        'booking_id': 'B0004',
        'cloth_id': 'C0002',
        'reviewer_id': 'U0001',
        'reviewee_id': 'U0005',
        'rating': 5,
        'comment': 'Great renter! Returned the item on time in perfect condition.',
        'review_date': '2024-10-17'
    }
]

# Create DataFrames and save to CSV
users_df = pd.DataFrame(users_data)
users_df.to_csv(os.path.join(DATA_DIR, 'users.csv'), index=False)
print(f"✅ Created users.csv with {len(users_df)} users")

clothes_df = pd.DataFrame(clothes_data)
clothes_df.to_csv(os.path.join(DATA_DIR, 'clothes.csv'), index=False)
print(f"✅ Created clothes.csv with {len(clothes_df)} clothes")

bookings_df = pd.DataFrame(bookings_data)
bookings_df.to_csv(os.path.join(DATA_DIR, 'bookings.csv'), index=False)
print(f"✅ Created bookings.csv with {len(bookings_df)} bookings")

reviews_df = pd.DataFrame(reviews_data)
reviews_df.to_csv(os.path.join(DATA_DIR, 'reviews.csv'), index=False)
print(f"✅ Created reviews.csv with {len(reviews_df)} reviews")

print("\n🎉 Sample data initialized successfully!")
print("\n📝 Test Credentials:")
print("Email: priya@example.com | Password: password123 (Owner)")
print("Email: rahul@example.com | Password: password123 (Renter)")
print("Email: ananya@example.com | Password: password123 (Both)")
