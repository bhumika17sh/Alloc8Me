# ClothShare - Cloth Rental Marketplace

A Python/Streamlit-based cloth rental marketplace where owners can list clothes they don't wear and renters can browse and book items. The platform handles washing, shipping, and transactions.

## 🌟 Features

### For Renters
- Browse available clothes with advanced filters (category, size, location, price)
- View detailed cloth information with owner details
- Book clothes for specific date ranges
- Track rental status and logistics (washing, shipping)
- View rental history and manage active bookings

### For Owners
- List clothes with detailed descriptions and pricing
- Manage listings (mark available/unavailable)
- View and manage booking requests
- Track earnings and statistics
- Accept or decline rental requests

### Platform Features
- User authentication (login/register)
- Dual user types: Renters, Owners, or Both
- Booking management system
- Review and rating system
- Admin logistics tracking (washing, shipping status)
- Secure deposit handling

## 📁 Project Structure

```
cloth_rental/
├── app.py                  # Main application file
├── pages/                  # Application pages
│   ├── __init__.py
│   ├── browse_clothes.py   # Browse and search clothes
│   ├── list_cloth.py       # List new clothes
│   ├── my_rentals.py       # Renter dashboard
│   ├── my_listings.py      # Owner dashboard
│   └── profile.py          # User profile
├── utils/                  # Utility modules
│   ├── auth.py            # Authentication functions
│   ├── database.py        # Database operations
│   └── helpers.py         # Helper functions
├── data/                   # CSV data storage
│   ├── users.csv
│   ├── clothes.csv
│   ├── bookings.csv
│   └── reviews.csv
├── assets/                 # Static assets
│   └── images/
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.9 or higher
- pip package manager

### Installation

1. Navigate to the project directory:
```bash
cd cloth_rental
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

4. Open your browser and navigate to:
```
http://localhost:8501
```

## 👥 Test Credentials

The application comes with sample data. You can login with these credentials:

| Email | Password | User Type |
|-------|----------|-----------|
| priya@example.com | password123 | Owner |
| rahul@example.com | password123 | Renter |
| ananya@example.com | password123 | Both |
| vikram@example.com | password123 | Owner |
| sneha@example.com | password123 | Renter |

## 📊 Sample Data

The application includes:
- 5 sample users (owners and renters)
- 8 sample cloth listings (various categories)
- 4 sample bookings (different statuses)
- 2 sample reviews

## 🎯 Categories

- Formal Wear
- Casual Wear
- Party Wear
- Traditional Wear
- Wedding Wear
- Sports Wear
- Accessories

## 💡 How It Works

### For Renters:
1. Register/Login as a renter
2. Browse available clothes using filters
3. View detailed information about items
4. Select rental dates and book
5. Track washing and shipping status
6. Receive and wear the item
7. Return after rental period
8. Leave a review

### For Owners:
1. Register/Login as an owner
2. List your clothes with details and pricing
3. Receive booking requests
4. Accept or decline requests
5. Platform handles washing and shipping
6. Earn money from rentals
7. Receive returned items

### Platform Services:
- Professional washing after each rental
- Secure shipping to and from renters
- Quality guarantee
- Dispute resolution
- Secure payment handling
- Insurance coverage

## 🔒 Security

- Passwords are hashed using SHA256
- User authentication required for sensitive operations
- Secure session management
- Data validation on all inputs

## 📱 User Interface

- Clean, modern design with gradient themes
- Responsive layout
- Intuitive navigation
- Status badges and icons
- Real-time updates

## 🛠️ Technology Stack

- **Framework:** Streamlit
- **Language:** Python 3.9+
- **Data Storage:** CSV files (can be upgraded to database)
- **Authentication:** Custom implementation with password hashing
- **UI Components:** Streamlit native components

## 🔮 Future Enhancements

- Image upload functionality
- Payment gateway integration
- Real-time chat between owners and renters
- Advanced search with AI recommendations
- Mobile app version
- Email/SMS notifications
- Calendar integration
- Social media sharing
- Wishlist functionality
- Referral program

## 📝 Notes

- This is a prototype application using CSV files for data storage
- For production use, migrate to a proper database (PostgreSQL, MongoDB, etc.)
- Image upload feature is planned for future releases
- Payment integration is a placeholder for now

## 🤝 Contributing

This is a demonstration project. For production deployment:
1. Implement proper database
2. Add payment gateway
3. Implement image storage (AWS S3, Cloudinary)
4. Add email/SMS notifications
5. Implement proper security measures
6. Add comprehensive testing

## 📄 License

This project is created for demonstration purposes.

## 👨‍💻 Developer

Created as a cloth rental marketplace solution similar to Airbnb but for fashion.

---

**Happy Renting! 👗👔🥻**
