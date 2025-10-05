### Users Router ###

from fastapi import APIRouter, HTTPException, status
from db.models.user import User
from db.schemas.user import user_schema, users_schema
from db.client import client
from bson import ObjectId


### Router Configuration
router = APIRouter(prefix="/usersdb", 
                   tags=["UsersDB"], 
                   responses={status.HTTP_404_NOT_FOUND: {"message": "Not found"}})


### Get all users
@router.get("/", response_model=list[User])
async def get_users():

    users = users_schema(client.users.find())
    return users


### Get user by ID
@router.get("/{id}")
async def get_user(id: str):

    user = search_user("_id", ObjectId(id))
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


### Create new user
# 68e1a7fed9186aaf8aa7bff5
# 68e1a898d9186aaf8aa7bff6
@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_user(user: User):

    if type(search_user("email", user.email)) == User:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="The user already exists")

    user_dict = dict(user)
    del user_dict["id"]

    id = client.users.insert_one(user_dict).inserted_id

    new_user = user_schema(client.users.find_one({"_id": id}))

    return User(**new_user)


### Put user by ID
@router.put("/{id}", response_model=User)
async def update_user(user: User):

    user_dict = dict(user)
    del user_dict["id"]

    try:
        client.users.find_one_and_update({"_id": ObjectId(user.id)}, {"$set": dict(user_dict)})
    except:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    return search_user("_id", ObjectId(user.id))


### Delete user by ID
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(id: str):

    found = client.users.find_one_and_delete({"_id": ObjectId(id)})

    if not found:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")


### Get user by email
def search_user(field: str, value):

    try:
        user = user_schema(client.users.find_one({field: value}))
        return User(**user)
    except:
        return {"message": "User not found"}
