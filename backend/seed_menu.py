#!/usr/bin/env python3
"""
Seed script to populate the database with initial menu items
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
from pathlib import Path

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Menu data from mock.js
MENU_ITEMS = [
    # Breakfast
    {"name": "Puri Sabji", "description": "Crispy puris served with potato curry", "price": 60, "category": "breakfast"},
    {"name": "Dosa", "description": "South Indian crispy crepe with sambar and chutney", "price": 70, "category": "breakfast"},
    {"name": "Idli Sambar", "description": "Steamed rice cakes with lentil soup", "price": 50, "category": "breakfast"},
    {"name": "Upma", "description": "Savory semolina porridge with vegetables", "price": 45, "category": "breakfast"},
    {"name": "Poha", "description": "Flattened rice with peanuts and spices", "price": 40, "category": "breakfast"},
    
    # Lunch
    {"name": "Chicken Biryani", "description": "Fragrant basmati rice with tender chicken", "price": 180, "category": "lunch"},
    {"name": "Mutton Curry", "description": "Slow-cooked mutton in rich gravy", "price": 220, "category": "lunch"},
    {"name": "Paneer Butter Masala", "description": "Cottage cheese in creamy tomato gravy", "price": 160, "category": "lunch"},
    {"name": "Dal Tadka", "description": "Yellow lentils tempered with spices", "price": 120, "category": "lunch"},
    {"name": "Veg Thali", "description": "Complete meal with rice, roti, dal, sabji, and sweet", "price": 150, "category": "lunch"},
    {"name": "Fish Curry", "description": "Fresh fish in traditional Odia spices", "price": 200, "category": "lunch"},
    
    # Dinner
    {"name": "Tandoori Chicken", "description": "Clay oven roasted chicken with spices", "price": 280, "category": "dinner"},
    {"name": "Butter Naan with Dal Makhani", "description": "Soft bread with creamy black lentils", "price": 140, "category": "dinner"},
    {"name": "Prawn Masala", "description": "Succulent prawns in spicy gravy", "price": 250, "category": "dinner"},
    {"name": "Palak Paneer", "description": "Cottage cheese in spinach gravy", "price": 150, "category": "dinner"},
    {"name": "Chicken Tikka Masala", "description": "Grilled chicken in tomato cream sauce", "price": 240, "category": "dinner"},
    
    # Fast Food
    {"name": "Veg Fried Rice", "description": "Stir-fried rice with vegetables", "price": 100, "category": "fastFood"},
    {"name": "Chicken Fried Rice", "description": "Fried rice with chicken chunks", "price": 130, "category": "fastFood"},
    {"name": "Veg Momos", "description": "Steamed dumplings with vegetable filling", "price": 80, "category": "fastFood"},
    {"name": "Chicken Momos", "description": "Steamed dumplings with chicken filling", "price": 100, "category": "fastFood"},
    {"name": "Chowmein", "description": "Stir-fried noodles with vegetables", "price": 90, "category": "fastFood"},
    {"name": "Spring Rolls", "description": "Crispy rolls with vegetable filling", "price": 70, "category": "fastFood"},
]

# Today's Special items
SPECIAL_ITEMS = [
    {"name": "Chhena Poda", "description": "Traditional Odia cottage cheese dessert", "price": 80, "original_price": 100, "category": "breakfast", "is_special": True},
    {"name": "Mutton Biryani", "description": "Special weekend biryani with tender mutton", "price": 250, "original_price": 300, "category": "lunch", "is_special": True},
]


async def seed_menu():
    """Seed the database with menu items"""
    mongo_url = os.environ['MONGO_URL']
    client = AsyncIOMotorClient(mongo_url)
    db = client[os.environ['DB_NAME']]
    
    try:
        # Check if menu items already exist
        existing_count = await db.menu_items.count_documents({})
        if existing_count > 0:
            print(f"⚠️  Database already has {existing_count} menu items.")
            response = input("Do you want to clear and reseed? (yes/no): ")
            if response.lower() != 'yes':
                print("Seeding cancelled.")
                return
            
            # Clear existing menu items
            await db.menu_items.delete_many({})
            print("✓ Cleared existing menu items")
        
        # Insert regular menu items
        for item in MENU_ITEMS:
            item['is_active'] = True
            item['is_special'] = False
            await db.menu_items.insert_one(item)
        
        print(f"✓ Inserted {len(MENU_ITEMS)} regular menu items")
        
        # Insert special items
        for item in SPECIAL_ITEMS:
            item['is_active'] = True
            await db.menu_items.insert_one(item)
        
        print(f"✓ Inserted {len(SPECIAL_ITEMS)} special menu items")
        print(f"\n🎉 Total {len(MENU_ITEMS) + len(SPECIAL_ITEMS)} menu items seeded successfully!")
        
    except Exception as e:
        print(f"❌ Error seeding database: {str(e)}")
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(seed_menu())
