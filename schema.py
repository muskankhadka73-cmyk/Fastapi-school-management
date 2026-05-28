from pydantic import BaseModel
from typing import Optional

# 1. Define the Data Model
class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None

class UserProfile(BaseModel):
    username: str
    email: str
    age: int
    is_active: bool = True  
    bio: Optional[str] = None


# A simple dependency function
async def common_parameters(q: Optional[str] = None, skip: int = 0, limit: int = 100):
    return {"q": q, "skip": skip, "limit": limit}

class ProductCreate(BaseModel):
    name: str
    description: str | None = None
    price: float
    quantity: int = 0