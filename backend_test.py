#!/usr/bin/env python3
"""
Backend API Testing for Maa Samaleswari Restaurant
Tests all backend endpoints as documented in test_result.md
"""

import requests
import json
from datetime import datetime
import sys

# Use the production URL from frontend/.env
BASE_URL = "https://odisha-cuisine.preview.emergentagent.com/api"

def test_booking_api_post():
    """Test POST /api/bookings - High Priority"""
    print("\n=== Testing POST /api/bookings ===")
    
    # Test 1: Valid booking data
    valid_booking = {
        "name": "Rajesh Kumar",
        "email": "rajesh.kumar@example.com",
        "phone": "+91-9876543210",
        "guests": 4,
        "date": "2024-01-15",
        "time": "19:30",
        "message": "Anniversary dinner reservation"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/bookings", json=valid_booking, timeout=10)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            data = response.json()
            required_fields = ["id", "status", "message"]
            if all(field in data for field in required_fields):
                print("✅ Valid booking creation: PASSED")
                print(f"   - Booking ID: {data.get('id')}")
                print(f"   - Status: {data.get('status')}")
                print(f"   - Message: {data.get('message')}")
            else:
                print("❌ Valid booking creation: FAILED - Missing required response fields")
                return False
        else:
            print(f"❌ Valid booking creation: FAILED - Status {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Valid booking creation: ERROR - {str(e)}")
        return False
    
    # Test 2: Invalid email format
    invalid_email_booking = {
        "name": "Test User",
        "email": "invalid-email",
        "phone": "+91-9876543210",
        "guests": 2,
        "date": "2024-01-15",
        "time": "19:30"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/bookings", json=invalid_email_booking, timeout=10)
        print(f"\nInvalid email test - Status Code: {response.status_code}")
        if response.status_code == 422:  # FastAPI validation error
            print("✅ Invalid email validation: PASSED")
        else:
            print(f"❌ Invalid email validation: FAILED - Expected 422, got {response.status_code}")
            
    except Exception as e:
        print(f"❌ Invalid email validation: ERROR - {str(e)}")
    
    # Test 3: Missing required fields
    incomplete_booking = {
        "name": "Test User",
        "email": "test@example.com"
        # Missing phone, guests, date, time
    }
    
    try:
        response = requests.post(f"{BASE_URL}/bookings", json=incomplete_booking, timeout=10)
        print(f"\nMissing fields test - Status Code: {response.status_code}")
        if response.status_code == 422:  # FastAPI validation error
            print("✅ Missing fields validation: PASSED")
        else:
            print(f"❌ Missing fields validation: FAILED - Expected 422, got {response.status_code}")
            
    except Exception as e:
        print(f"❌ Missing fields validation: ERROR - {str(e)}")
    
    return True

def test_menu_api_get():
    """Test GET /api/menu - High Priority"""
    print("\n=== Testing GET /api/menu ===")
    
    try:
        response = requests.get(f"{BASE_URL}/menu", timeout=10)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Response structure: {list(data.keys())}")
            
            # Check for required categories
            required_categories = ["breakfast", "lunch", "dinner", "fastFood"]
            if all(category in data for category in required_categories):
                print("✅ Menu categories structure: PASSED")
                
                # Check items in each category
                total_items = 0
                for category in required_categories:
                    items = data[category]
                    total_items += len(items)
                    print(f"   - {category}: {len(items)} items")
                    
                    # Check item structure for first item if exists
                    if items:
                        first_item = items[0]
                        required_fields = ["id", "name", "description", "price"]
                        if all(field in first_item for field in required_fields):
                            print(f"     ✅ Item structure valid: {first_item['name']}")
                        else:
                            print(f"     ❌ Item structure invalid: Missing fields in {first_item}")
                            return False
                
                print(f"✅ Total menu items found: {total_items}")
                return True
            else:
                print("❌ Menu categories: FAILED - Missing required categories")
                return False
        else:
            print(f"❌ Menu API: FAILED - Status {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Menu API: ERROR - {str(e)}")
        return False

def test_menu_specials_api():
    """Test GET /api/menu/specials - High Priority"""
    print("\n=== Testing GET /api/menu/specials ===")
    
    try:
        response = requests.get(f"{BASE_URL}/menu/specials", timeout=10)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Number of specials: {len(data)}")
            
            if len(data) >= 2:
                print("✅ Special items count: PASSED (Expected 2+ items)")
                
                # Check for specific items mentioned in test_result.md
                special_names = [item.get('name', '') for item in data]
                print(f"Special items: {special_names}")
                
                expected_specials = ["Chhena Poda", "Mutton Biryani"]
                found_specials = [name for name in expected_specials if name in special_names]
                
                if len(found_specials) >= 2:
                    print(f"✅ Expected specials found: {found_specials}")
                else:
                    print(f"⚠️  Expected specials partially found: {found_specials}")
                
                # Check item structure
                if data:
                    first_special = data[0]
                    required_fields = ["id", "name", "description", "price", "originalPrice"]
                    if all(field in first_special for field in required_fields):
                        print("✅ Special item structure: PASSED")
                        print(f"   - Sample: {first_special['name']} - ₹{first_special['price']} (was ₹{first_special['originalPrice']})")
                        return True
                    else:
                        print(f"❌ Special item structure: FAILED - Missing fields in {first_special}")
                        return False
            else:
                print(f"❌ Special items count: FAILED - Expected 2+, got {len(data)}")
                return False
        else:
            print(f"❌ Menu Specials API: FAILED - Status {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Menu Specials API: ERROR - {str(e)}")
        return False

def test_bookings_get_api():
    """Test GET /api/bookings - Medium Priority"""
    print("\n=== Testing GET /api/bookings ===")
    
    try:
        response = requests.get(f"{BASE_URL}/bookings", timeout=10)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Number of bookings: {len(data)}")
            
            if len(data) > 0:
                # Check if sorted by created_at (newest first)
                first_booking = data[0]
                print(f"Latest booking: {first_booking.get('name')} - {first_booking.get('created_at')}")
                
                # Check booking structure
                required_fields = ["id", "name", "email", "phone", "guests", "date", "time", "status", "created_at"]
                if all(field in first_booking for field in required_fields):
                    print("✅ Booking structure: PASSED")
                    print("✅ Bookings retrieval: PASSED")
                    return True
                else:
                    print(f"❌ Booking structure: FAILED - Missing fields in {first_booking}")
                    return False
            else:
                print("✅ Bookings retrieval: PASSED (No bookings found - this is acceptable)")
                return True
        else:
            print(f"❌ Bookings GET API: FAILED - Status {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Bookings GET API: ERROR - {str(e)}")
        return False

def test_api_root():
    """Test API root endpoint"""
    print("\n=== Testing API Root ===")
    
    try:
        response = requests.get(f"{BASE_URL}/", timeout=10)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Response: {data}")
            if "message" in data:
                print("✅ API Root: PASSED")
                return True
        
        print(f"❌ API Root: FAILED - Status {response.status_code}")
        return False
        
    except Exception as e:
        print(f"❌ API Root: ERROR - {str(e)}")
        return False

def main():
    """Run all backend API tests"""
    print("🚀 Starting Backend API Tests for Maa Samaleswari Restaurant")
    print(f"Testing against: {BASE_URL}")
    print("=" * 60)
    
    test_results = {}
    
    # Test API root first
    test_results["api_root"] = test_api_root()
    
    # High Priority Tests
    test_results["booking_post"] = test_booking_api_post()
    test_results["menu_get"] = test_menu_api_get()
    test_results["menu_specials"] = test_menu_specials_api()
    
    # Medium Priority Tests
    test_results["bookings_get"] = test_bookings_get_api()
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for result in test_results.values() if result)
    total = len(test_results)
    
    for test_name, result in test_results.items():
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{test_name.replace('_', ' ').title()}: {status}")
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All backend API tests PASSED!")
        return 0
    else:
        print("⚠️  Some backend API tests FAILED!")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)