import uvicorn
from fastapi import FastAPI, Depends
from pydantic import BaseModel
from schema import Item, UserProfile, common_parameters
from typing import Optional

# Create FastAPI app
app = FastAPI()


# Root route
@app.get("/")
def root():
    return {"message": "Hello World, welcome to FastAPI!"}


# Home route
@app.get("/home")
def home():
    return {"message": "Hello World, HOME"}
@app.get("/user")
def user():
    return{"userprofile": "This is the user profile route."}


# Add numbers route
@app.post("/add")
def add(number1: int, number2: int):
    return {"sum": number1 + number2}


# Path parameter route
@app.get("/items/{item_id}")
def read_item(item_id: int):

    # Check datatype
    d_types = type(item_id)

    return {
        "item_id": item_id,
        "type": str(d_types)
    }


# POST item route
@app.post("/items/")
async def create_item(item: Item):

    # Convert Pydantic object to dictionary
    item_dict = item.dict()

    # Add tax if available
    if item.tax:
        price_with_tax = item.price + item.tax
        item_dict.update({"price_with_tax": price_with_tax})

    return item_dict


# Create user route
@app.post("/create-user/")
async def create_user(user: UserProfile):

    user_message = (
        f"User {user.username} created with email {user.email}"
    )

    # Simple validation
    if user.age < 18:
        return {
            "status": "error",
            "message": "User is too young"
        }

    return {
        "status": "success",
        "message": user_message,
        "received_data": user.dict()
    }

if __name__ == "__main__":

    print("Server started!")
    print("Open browser:")
    print("http://127.0.0.1:8001/docs")

    uvicorn.run(app, host="127.0.0.1", port=8001)



# Using the dependency in a route
@app.get("/products/")
async def read_products(commons: dict = Depends(common_parameters)):
    return {"message": "Products retrieved", "params": commons}



@app.get("/orders/")
async def read_orders(commons: dict = Depends(common_parameters)):
    return {"message": "Orders retrieved", "params": commons}

print("Routes using Dependency Injection added.")