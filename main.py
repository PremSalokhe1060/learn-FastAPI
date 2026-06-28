from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name:str
    age:int



# Route ex. home route
@app.get("/")
def home():
    return {"message": "Hello World from FastAPI"}

@app.get("/about")
def about():
    return {"message":"This is about page"}

@app.get("/users/{user_id}")
def get_users(user_id:int):
    return {
        "user_id": user_id
    }

# Default parameters    
@app.get("/products")
def get_users(limit: int = 10):
    return {"limit":limit}

# optional and default params
@app.get("/items")
def get_users(name: str = None, price:int=10):
    return {
        "name":name,
        "price":price
    }
    
# POST REQUESTS
@app.post("/create-user")
def create_user(user:User):
    return {
        "message":"Userr created",
        "data":user
    }