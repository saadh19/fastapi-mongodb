from fastapi import APIRouter, HTTPException
from bson import ObjectId
from app.database import collection
from app.models import User, UpdateAge

router = APIRouter()

@router.post("/users/")
def create_user(user: User):
    result = collection.insert_one(user.dict())
    return {"id": str(result.inserted_id)}

@router.get("/users/")
def get_users():
    users = []
    for user in collection.find():
        user["_id"] = str(user["_id"])
        users.append(user)
    return users

@router.get("/users/name/{name}")  
def get_user_by_name(name: str):
    users = []
    for user in collection.find({"name": name}):
        user["_id"] = str(user["_id"])
        users.append(user)
    return users

@router.get("/users/age/{age}") 
def get_user_by_age(age: int):
    users = []
    for user in collection.find({"age": age}):
        user["_id"] = str(user["_id"])
        users.append(user)
    return users

@router.put("/users/{name}/age")
def update_user_age(name: str, data: UpdateAge):
    result = collection.update_one(
        {"name": name},
        {"$set": {"age": data.age}}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "Age updated successfully"}

@router.delete("/users/{name}")
def delete_user(name: str):
    result = collection.delete_one({"name": name})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="User not found")
    
    return {"message": f"{name} deleted successfully"}