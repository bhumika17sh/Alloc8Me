# ClothShare - Quick Start Guide

## 🚀 Launch the Application

```bash
cd /vercel/sandbox/cloth_rental
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## 👥 Test Login Credentials

All test accounts use password: **password123**

### Owner Accounts (Can list clothes)
- **priya@example.com** - Mumbai, 3 listings
- **vikram@example.com** - Jaipur, 2 listings

### Renter Accounts (Can rent clothes)
- **rahul@example.com** - Delhi, has bookings
- **sneha@example.com** - Hyderabad, has bookings

### Both (Can list and rent)
- **ananya@example.com** - Bangalore, 3 listings + rentals

## 🎯 Quick Test Flow

### Test as Renter (rahul@example.com)
1. Login with rahul@example.com / password123
2. Click "🔍 Browse Clothes"
3. Apply filters (e.g., Category: Wedding Wear)
4. Click "View Details" on any item
5. Select dates and book
6. Go to "🎫 My Rentals" to see bookings

### Test as Owner (priya@example.com)
1. Login with priya@example.com / password123
2. Click "➕ List Cloth"
3. Fill in the form and submit
4. Go to "📋 My Listings" to see your items
5. Check "Booking Requests" tab to manage bookings

### Test as Both (ananya@example.com)
1. Login with ananya@example.com / password123
2. Access all features (browse, list, rentals, listings)
3. View profile statistics

## 📊 Sample Data Overview

### Users: 5
- 2 Owners
- 2 Renters  
- 1 Both

### Clothes: 8 listings
- Wedding Wear (2)
- Party Wear (3)
- Traditional Wear (2)
- Formal Wear (1)

### Bookings: 4
- 1 Pending (awaiting owner approval)
- 1 Confirmed (approved, preparing)
- 1 Active (currently rented)
- 1 Completed (returned)

## 🎨 Features to Explore

### Home Page
- Hero section with platform overview
- How it works for renters and owners
- Popular categories

### Browse Clothes
- Grid view of available items
- Filters: Category, Size, Location, Price
- Detailed item view with booking

### List Cloth
- Comprehensive listing form
- Pricing calculator
- Terms and conditions

### My Rentals (Renters)
- Active, Pending, Completed tabs
- Booking details with logistics tracking
- Owner contact information

### My Listings (Owners)
- Manage cloth listings
- View booking requests
- Accept/decline bookings
- Earnings dashboard

### Profile
- User information
- Statistics dashboard
- Edit profile (coming soon)
- Account settings

## 💡 Tips

1. **Browse without login** - You can view the home page without logging in
2. **Multiple user types** - Try logging in as different users to see different perspectives
3. **Booking flow** - Complete flow from browse → view → book → track
4. **Owner management** - Accept/decline bookings, manage listings
5. **Status tracking** - See washing and shipping status for bookings

## 🔧 Troubleshooting

### Application won't start
```bash
# Install dependencies
pip install -r requirements.txt

# Or install individually
pip install streamlit pandas
```

### Data not showing
- Check that CSV files exist in `/data` folder
- Verify CSV files have proper headers

### Login issues
- Use exact email addresses listed above
- Password is: password123 (all lowercase)
- Check for typos

## 📝 Notes

- This is a demonstration application
- Data is stored in CSV files
- Images are placeholders (upload feature coming soon)
- Payment integration is simulated

## 🎉 Enjoy Testing!

Explore all features and see how the cloth rental marketplace works!
