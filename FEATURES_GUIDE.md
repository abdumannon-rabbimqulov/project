# Kwork Marketplace - Features & User Guide

Complete guide to all features and how to use them.

## Table of Contents
1. [User Registration & Authentication](#user-registration--authentication)
2. [Profile Management](#profile-management)
3. [Service Management](#service-management)
4. [Browsing & Searching](#browsing--searching)
5. [Order Management](#order-management)
6. [Reviews & Ratings](#reviews--ratings)
7. [Messaging System](#messaging-system)
8. [Dashboard](#dashboard)
9. [Admin Features](#admin-features)

## User Registration & Authentication

### Register as New User

1. **Navigate to Registration**
   - Click "Sign Up" button on home page
   - Or go to: `/users/register/`

2. **Fill Registration Form**
   - Username (unique, 3-30 characters)
   - Email address
   - First name
   - Last name
   - Select role: Client, Freelancer, or Both
   - Password (minimum 8 characters)
   - Confirm password

3. **Submit**
   - Click "Create Account"
   - You'll be redirected to login page

### Login

1. **Navigate to Login**
   - Click "Login" button
   - Or go to: `/users/login/`

2. **Enter Credentials**
   - Username
   - Password

3. **Submit**
   - Click "Login"
   - You'll be redirected to home page

### Logout

- Click your username in top-right corner
- Select "Logout"
- Session will be terminated

## Profile Management

### View Your Profile

1. Click your username in top-right corner
2. Select "My Profile"
3. Or go to: `/users/profile/<your-username>/`

### View Other User Profile

1. Click on any freelancer's name
2. Or search for user and click their profile link
3. View their services and reviews

### Edit Your Profile

1. Go to your profile page
2. Click "Edit Profile" button
3. Update information:
   - First name & Last name
   - Avatar (upload image)
   - Bio (professional description)
   - Country & City
   - Phone number
   - Skills (comma-separated)
   - Hourly rate (for freelancers)

4. Click "Save Changes"

### Profile Information

Your profile displays:
- Avatar image
- Full name
- Username
- Role badge (Client/Freelancer)
- Verification badge (if verified)
- Average rating
- Total reviews count
- Bio
- Location
- Skills
- Services (if freelancer)

## Service Management

### Create Service (Freelancers Only)

1. **Navigate to Create Service**
   - Click "Create Service" from dashboard
   - Or go to: `/create-service/`

2. **Fill Service Form**
   - **Title**: Service name (50-200 characters)
   - **Description**: Detailed description of what you offer
   - **Category**: Select from available categories
   - **Price**: Service price in USD
   - **Delivery Time**: Number of days to complete
   - **Revisions**: Number of revisions included

3. **Submit**
   - Click "Create Service"
   - Service will be created and published

### Edit Service

1. Go to service detail page
2. Click "Edit" button (only if you own it)
3. Update any field
4. Click "Save Changes"

### Delete Service

1. Go to service detail page
2. Click "Delete" button
3. Confirm deletion
4. Service will be removed

### Service Status

- **Active**: Service is published and visible
- **Inactive**: Service is hidden from search
- **Archived**: Service is no longer available

### Service Information

Each service displays:
- Title and description
- Category
- Price
- Delivery time
- Number of revisions
- Freelancer information
- Average rating
- Number of reviews
- Total orders
- Service images (carousel)

## Browsing & Searching

### Browse All Services

1. Click "Browse Services" from navigation
2. Or go to: `/services/`

### Search Services

1. Enter keyword in search box
2. Click "Search" or press Enter
3. Results will be filtered

### Filter by Category

1. Go to services page
2. Select category from dropdown
3. Click "Apply Filters"

### Filter by Price

1. Go to services page
2. Enter minimum price
3. Enter maximum price
4. Click "Apply Filters"

### Filter by Rating

1. Go to services page
2. Select rating: 4+, 3+, 2+, 1+
3. Click "Apply Filters"

### Sort Services

1. Go to services page
2. Select sort option:
   - Newest (default)
   - Price: Low to High
   - Price: High to Low
   - Highest Rated
   - Most Popular

3. Click "Apply Filters"

### Pagination

- Services are displayed 12 per page
- Use pagination controls at bottom
- Click page number or Next/Previous

## Order Management

### Place Order

1. **Find Service**
   - Search or browse services
   - Click on service

2. **View Details**
   - Review service information
   - Check freelancer profile
   - Read reviews

3. **Place Order**
   - Click "Order Now" button
   - Fill order form:
     - Order title
     - Description (optional)
     - Detailed requirements

4. **Confirm**
   - Review order summary
   - Click "Place Order"

### Track Order Status

1. Go to dashboard
2. View "My Orders" section
3. Click on order to see details

### Order Status Flow

1. **Pending**
   - Order created, waiting for freelancer
   - Freelancer can accept or decline

2. **Accepted**
   - Freelancer accepted the order
   - Work is being done

3. **In Progress**
   - Freelancer is working on order
   - You can add updates

4. **Completed**
   - Work is finished
   - You can leave review

5. **Cancelled**
   - Order was cancelled
   - No further action possible

### Cancel Order

1. Go to order details
2. Click "Cancel Order" button
3. Confirm cancellation
4. Order status changes to "Cancelled"

### Add Order Update

1. Go to order details page
2. Scroll to "Add Update" section
3. Type your message
4. Optionally attach file
5. Click "Post Update"

### View Order Communication

1. Go to order details
2. Scroll to "Updates" section
3. View all messages and updates
4. See who posted and when

## Reviews & Ratings

### Leave Review (After Order Completion)

1. **Complete Order**
   - Order must be marked as completed

2. **Leave Review**
   - Go to completed order
   - Click "Leave Review" button
   - Or go to: `/reviews/create/<order_id>/`

3. **Fill Review Form**
   - **Rating**: Select 1-5 stars
   - **Comment**: Write detailed feedback
   - **Communication Rating**: Rate responsiveness
   - **Quality Rating**: Rate work quality
   - **Timeliness Rating**: Rate delivery speed

4. **Submit**
   - Click "Submit Review"
   - Review will be published

### View Reviews

1. Go to service detail page
2. Scroll to "Reviews" section
3. View all reviews with ratings
4. See reviewer name and date

### Review Information

Each review displays:
- Reviewer name
- Date posted
- Star rating (1-5)
- Comment text
- Aspect ratings (communication, quality, timeliness)

### Average Rating Calculation

- Automatically calculated from all reviews
- Displayed on service page
- Displayed on freelancer profile
- Used for sorting and filtering

## Messaging System

### Start Conversation

1. **From Freelancer Profile**
   - Go to freelancer profile
   - Click "Message" button

2. **From Order Page**
   - Go to order details
   - Click "Message Freelancer/Client"

3. **From Messages Page**
   - Go to: `/messages/conversations/`
   - Click "New Conversation"
   - Select user to message

### View Conversations

1. Go to: `/messages/conversations/`
2. View list of all conversations
3. Click on conversation to open

### Send Message

1. Open conversation
2. Type message in text box
3. Click "Send" button
4. Message appears immediately

### Message Features

- Real-time message display
- Message timestamps
- Sender identification
- Read status
- File attachment support
- Conversation history

### Conversation List

Shows:
- Other participant name
- Last message preview
- Last message date
- Unread indicator

## Dashboard

### Access Dashboard

1. Click your username in top-right
2. Select "Dashboard"
3. Or go to: `/users/dashboard/`

### Freelancer Dashboard

Displays:
- **Statistics**
  - Number of active services
  - Number of orders
  - Average rating
  - Total reviews

- **My Services**
  - List of all your services
  - Price and order count
  - Links to view/edit/delete

- **Recent Orders**
  - Latest orders received
  - Order status
  - Client information
  - Links to order details

### Client Dashboard

Displays:
- **Statistics**
  - Total orders placed
  - Spending summary
  - Active orders

- **My Orders**
  - Table of all orders
  - Service name
  - Freelancer name
  - Price and status
  - Order date
  - Links to view details

## Admin Features

### Access Admin Panel

1. Go to: `/admin/`
2. Login with superuser credentials
3. Username: `admin`
4. Password: `admin123`

### Manage Users

1. Click "Users" in admin panel
2. View all registered users
3. Click user to edit:
   - Change role
   - Verify user
   - Modify profile information
   - Reset password

### Manage Categories

1. Click "Categories" in admin panel
2. View all service categories
3. Add new category:
   - Name
   - Slug
   - Description
   - Icon

4. Edit or delete existing categories

### Manage Services

1. Click "Services" in admin panel
2. View all services
3. Filter by:
   - Status
   - Category
   - Freelancer
   - Date created

4. Edit service:
   - Change title/description
   - Update price
   - Change status
   - Modify category

5. Delete service

### Manage Orders

1. Click "Orders" in admin panel
2. View all orders
3. Filter by:
   - Status
   - Client
   - Freelancer
   - Date created

4. View order details:
   - Client and freelancer info
   - Service details
   - Order requirements
   - Status and dates

### Manage Reviews

1. Click "Reviews" in admin panel
2. View all reviews
3. Filter by:
   - Rating
   - Freelancer
   - Date created

4. Moderate reviews:
   - View full review
   - Delete if inappropriate
   - View reviewer information

### Manage Conversations

1. Click "Conversations" in admin panel
2. View all conversations
3. See participants
4. View message count
5. Check last activity date

## Key Metrics

### User Metrics
- Total users registered
- Users by role (Client/Freelancer)
- Verified users
- Average user rating

### Service Metrics
- Total services
- Services by category
- Average service price
- Most popular services
- Services by status

### Order Metrics
- Total orders
- Orders by status
- Total revenue
- Average order value
- Order completion rate

### Review Metrics
- Total reviews
- Average rating
- Review distribution (1-5 stars)
- Most reviewed services

## Best Practices

### For Freelancers
1. Create detailed service descriptions
2. Upload high-quality images
3. Respond to messages quickly
4. Deliver quality work on time
5. Ask clients for reviews
6. Maintain professional communication
7. Update service regularly

### For Clients
1. Write clear requirements
2. Communicate expectations
3. Provide timely feedback
4. Leave honest reviews
5. Respect freelancer time
6. Be specific about needs
7. Provide necessary materials

### For Both
1. Use professional language
2. Respond promptly
3. Maintain professionalism
4. Resolve issues amicably
5. Keep communication clear
6. Document agreements
7. Build long-term relationships

## Troubleshooting

### Can't Login
- Check username/password
- Ensure account is created
- Clear browser cookies
- Try incognito mode

### Can't Upload Image
- Check file size (max 5MB)
- Use supported format (JPG, PNG, GIF)
- Ensure media folder exists
- Check disk space

### Order Not Appearing
- Refresh page
- Check order status
- Verify you're logged in
- Check if order was cancelled

### Message Not Sending
- Check internet connection
- Ensure recipient exists
- Verify conversation is open
- Try refreshing page

### Review Not Posting
- Order must be completed
- Fill all required fields
- Check for errors
- Refresh and try again

---

**For more help, refer to README.md and SETUP_GUIDE.md**
