# API Contracts & Backend Integration Protocol

## Overview
This document defines the API contracts, data models, and integration protocol for the Maa Samaleswari Restaurant website backend.

## Current Mock Data (mock.js)

### 1. Menu Items
- **Location**: `/app/frontend/src/mock.js`
- **Structure**: Object with categories (breakfast, lunch, dinner, fastFood)
- **Fields**: id, name, description, price
- **Status**: Currently static, needs database integration

### 2. Today's Special
- **Fields**: id, name, description, price, originalPrice
- **Status**: Static mock data

### 3. Testimonials
- **Fields**: id, name, rating, comment, date
- **Status**: Static mock data (not priority for backend)

### 4. Restaurant Info
- **Fields**: name, tagline, description, address, phone, email, hours, story
- **Status**: Static content (can remain in frontend)

---

## Backend Implementation Plan

### Database Models

#### 1. Booking Model
```python
{
  "_id": ObjectId,
  "name": str,
  "email": str,
  "phone": str,
  "guests": int,
  "date": str,
  "time": str,
  "message": str (optional),
  "status": str (default: "pending"),
  "created_at": datetime,
  "updated_at": datetime
}
```

#### 2. MenuItem Model
```python
{
  "_id": ObjectId,
  "name": str,
  "description": str,
  "price": float,
  "category": str (breakfast/lunch/dinner/fastFood),
  "is_active": bool (default: True),
  "is_special": bool (default: False),
  "original_price": float (optional, for specials),
  "created_at": datetime,
  "updated_at": datetime
}
```

---

## API Endpoints

### 1. Booking Endpoints

#### POST /api/bookings
- **Purpose**: Create new table booking request
- **Request Body**:
```json
{
  "name": "string",
  "email": "string",
  "phone": "string",
  "guests": "number",
  "date": "string",
  "time": "string",
  "message": "string (optional)"
}
```
- **Response**: 201 Created
```json
{
  "id": "string",
  "status": "pending",
  "message": "Booking request submitted successfully"
}
```

#### GET /api/bookings (Optional - Admin)
- **Purpose**: Get all booking requests
- **Response**: List of bookings

---

### 2. Menu Endpoints

#### GET /api/menu
- **Purpose**: Get all active menu items grouped by category
- **Response**: 200 OK
```json
{
  "breakfast": [...],
  "lunch": [...],
  "dinner": [...],
  "fastFood": [...]
}
```

#### GET /api/menu/specials
- **Purpose**: Get today's special items
- **Response**: 200 OK
```json
[
  {
    "id": "string",
    "name": "string",
    "description": "string",
    "price": number,
    "original_price": number
  }
]
```

#### POST /api/menu (Optional - Admin)
- **Purpose**: Add new menu item
- **Request Body**: MenuItem fields
- **Response**: 201 Created

#### PUT /api/menu/:id (Optional - Admin)
- **Purpose**: Update menu item
- **Response**: 200 OK

#### DELETE /api/menu/:id (Optional - Admin)
- **Purpose**: Delete menu item
- **Response**: 204 No Content

---

## Frontend Integration Steps

### 1. Contact Form (Contact.jsx)
- **Current**: Uses toast notification with mock submission
- **Update**: 
  - Replace mock submission with POST request to `/api/bookings`
  - Handle success/error responses
  - Show appropriate toast messages

### 2. Menu Page (Menu.jsx)
- **Current**: Imports static data from mock.js
- **Update**:
  - Fetch menu items from `/api/menu` on component mount
  - Add loading state while fetching
  - Handle error state if API fails

### 3. Home Page - Today's Special (Home.jsx)
- **Current**: Imports static todaysSpecial from mock.js
- **Update**:
  - Fetch from `/api/menu/specials`
  - Add loading skeleton
  - Handle empty state if no specials

---

## Migration Strategy

### Phase 1: Bookings (Priority)
1. Create Booking model in backend
2. Implement POST /api/bookings endpoint
3. Update Contact.jsx to use API
4. Test form submission and database storage

### Phase 2: Menu Items
1. Seed database with existing menu items from mock.js
2. Create MenuItem model
3. Implement GET /api/menu endpoint
4. Update Menu.jsx to fetch from API
5. Implement GET /api/menu/specials
6. Update Home.jsx Today's Special section

### Phase 3: Admin Endpoints (Optional)
1. Implement CRUD operations for menu items
2. Can be tested with curl/Postman

---

## Testing Checklist

### Backend Testing
- [ ] POST /api/bookings successfully creates booking
- [ ] Booking data is stored in MongoDB
- [ ] GET /api/menu returns all menu items grouped by category
- [ ] GET /api/menu/specials returns special items only
- [ ] Error handling for invalid requests

### Frontend Testing
- [ ] Contact form submits successfully
- [ ] Success toast appears after submission
- [ ] Form clears after successful submission
- [ ] Menu items load from API
- [ ] Today's Special loads from API
- [ ] Loading states work correctly
- [ ] Error states are handled gracefully

---

## Notes
- Keep mock.js as fallback during development
- All API routes must use `/api` prefix for Kubernetes routing
- Use environment variable for backend URL (REACT_APP_BACKEND_URL)
- Implement proper error handling on both frontend and backend
