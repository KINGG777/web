from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict, EmailStr
from typing import List, Optional, Dict
import uuid
from datetime import datetime, timezone


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Models
class StatusCheck(BaseModel):
    model_config = ConfigDict(extra="ignore")  # Ignore MongoDB's _id field
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class StatusCheckCreate(BaseModel):
    client_name: str


# Booking Models
class BookingCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str
    guests: int
    date: str
    time: str
    message: Optional[str] = ""

class Booking(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: str
    phone: str
    guests: int
    date: str
    time: str
    message: Optional[str] = ""
    status: str = "pending"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


# Menu Item Models
class MenuItemCreate(BaseModel):
    name: str
    description: str
    price: float
    category: str
    is_special: bool = False
    original_price: Optional[float] = None

class MenuItem(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    description: str
    price: float
    category: str
    is_active: bool = True
    is_special: bool = False
    original_price: Optional[float] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

# Add your routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "Maa Samaleswari Restaurant API"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.model_dump()
    status_obj = StatusCheck(**status_dict)
    
    # Convert to dict and serialize datetime to ISO string for MongoDB
    doc = status_obj.model_dump()
    doc['timestamp'] = doc['timestamp'].isoformat()
    
    _ = await db.status_checks.insert_one(doc)
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    # Exclude MongoDB's _id field from the query results
    status_checks = await db.status_checks.find({}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for check in status_checks:
        if isinstance(check['timestamp'], str):
            check['timestamp'] = datetime.fromisoformat(check['timestamp'])
    
    return status_checks


# Booking Routes
@api_router.post("/bookings", response_model=Dict)
async def create_booking(booking_input: BookingCreate):
    """Create a new table booking request"""
    try:
        booking_dict = booking_input.model_dump()
        booking_obj = Booking(**booking_dict)
        
        # Convert to dict and serialize datetime fields for MongoDB
        doc = booking_obj.model_dump()
        doc['created_at'] = doc['created_at'].isoformat()
        doc['updated_at'] = doc['updated_at'].isoformat()
        
        await db.bookings.insert_one(doc)
        return {
            "id": booking_obj.id,
            "status": "pending",
            "message": "Booking request submitted successfully! We will contact you shortly."
        }
    except Exception as e:
        logger.error(f"Error creating booking: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to create booking")

@api_router.get("/bookings", response_model=List[Booking])
async def get_bookings():
    """Get all booking requests (Admin endpoint)"""
    try:
        bookings = await db.bookings.find({}, {"_id": 0}).sort("created_at", -1).to_list(1000)
        
        # Convert ISO string timestamps back to datetime objects
        for booking in bookings:
            if isinstance(booking['created_at'], str):
                booking['created_at'] = datetime.fromisoformat(booking['created_at'])
            if isinstance(booking['updated_at'], str):
                booking['updated_at'] = datetime.fromisoformat(booking['updated_at'])
        
        return bookings
    except Exception as e:
        logger.error(f"Error fetching bookings: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch bookings")


# Menu Routes
@api_router.get("/menu", response_model=Dict)
async def get_menu():
    """Get all active menu items grouped by category"""
    try:
        menu_items = await db.menu_items.find({"is_active": True, "is_special": False}, {"_id": 0}).to_list(1000)
        
        # Group by category
        grouped_menu = {
            "breakfast": [],
            "lunch": [],
            "dinner": [],
            "fastFood": []
        }
        
        for item in menu_items:
            menu_item = MenuItem(**item)
            if menu_item.category in grouped_menu:
                grouped_menu[menu_item.category].append({
                    "id": menu_item.id,
                    "name": menu_item.name,
                    "description": menu_item.description,
                    "price": menu_item.price
                })
        
        return grouped_menu
    except Exception as e:
        logger.error(f"Error fetching menu: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch menu")

@api_router.get("/menu/specials", response_model=List[Dict])
async def get_specials():
    """Get today's special menu items"""
    try:
        special_items = await db.menu_items.find({"is_active": True, "is_special": True}, {"_id": 0}).to_list(100)
        
        specials = []
        for item in special_items:
            menu_item = MenuItem(**item)
            specials.append({
                "id": menu_item.id,
                "name": menu_item.name,
                "description": menu_item.description,
                "price": menu_item.price,
                "originalPrice": menu_item.original_price or menu_item.price
            })
        
        return specials
    except Exception as e:
        logger.error(f"Error fetching specials: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch specials")

@api_router.post("/menu", response_model=MenuItem)
async def create_menu_item(menu_item_input: MenuItemCreate):
    """Create a new menu item (Admin endpoint)"""
    try:
        menu_item_dict = menu_item_input.model_dump()
        menu_item_obj = MenuItem(**menu_item_dict)
        
        # Convert to dict and serialize datetime fields for MongoDB
        doc = menu_item_obj.model_dump()
        doc['created_at'] = doc['created_at'].isoformat()
        doc['updated_at'] = doc['updated_at'].isoformat()
        
        await db.menu_items.insert_one(doc)
        return menu_item_obj
    except Exception as e:
        logger.error(f"Error creating menu item: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to create menu item")

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()