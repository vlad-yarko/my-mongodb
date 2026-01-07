from fastapi import FastAPI, Query, Path, HTTPException
from pymongo import MongoClient
from motor.motor_asyncio import AsyncIOMotorClient
from pydantic import BaseModel
from bson import ObjectId
from typing import Optional


app = FastAPI()

sync_client = MongoClient("mongodb://localhost:27017")
async_client = AsyncIOMotorClient("mongodb://localhost:27017")


page_limit = 2



def serialize_dog(dog):
    dog["_id"] = str(dog["_id"])
    return dog


@app.get("/sync")
async def sync_mongo_get(page: int = Query(...)):
    database = sync_client["dogs_database"]
    collection = database["dogs"]
    dogs = collection.find().skip(page_limit * page).limit(page_limit)
    dogs = [serialize_dog(dog) for dog in dogs]
    return {
        "dogs": dogs
    }
    
    
class DogSchema(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None


@app.post("/sync")
async def sync_mongo_write(body: DogSchema):
    database = sync_client["dogs_database"]
    collection = database["dogs"]
    collection.insert_one(body.model_dump()) 
    return {
        "message": "ok"
    }


@app.patch("/sync/{id}")
async def sync_mongo_update(body: DogSchema, id: str = Path(...)):
    try:
        obj_id = ObjectId(id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid ObjectId")
    database = sync_client["dogs_database"]
    collection = database["dogs"]
    collection.update_one(
        {"_id": obj_id},
        {"$set": body.model_dump()}
    )
    return {
        "message": "ok"
    }


@app.delete("/sync/{id}")
async def sync_mongo_delete(id: str = Path(...)):
    try:
        obj_id = ObjectId(id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid ObjectId")
    database = sync_client["dogs_database"]
    collection = database["dogs"]
    collection.delete_one(
        {"_id": obj_id}
    )
    return {
        "message": "ok"
    }


@app.get("/sync/{id}")
async def sync_mongo_get_one(id: str = Path(...)):
    try:
        obj_id = ObjectId(id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid ObjectId")
    database = sync_client["dogs_database"]
    collection = database["dogs"]
    dog = collection.find_one(
        {"_id": obj_id}
    )
    return {
        "dog": serialize_dog(dog)
    }


# ---


@app.get("/async")
async def async_mongo_get(page: int = Query(...)):
    database = async_client["dogs_database"]
    collection = database["dogs"]
    cursor = collection.find().skip(page_limit * page).limit(page_limit)
    dogs = []
    async for dog in cursor:
        dogs.append(serialize_dog(dog))
    return {
        "dogs": dogs
    }


@app.post("/async")
async def async_mongo_write(body: DogSchema):
    database = async_client["dogs_database"]
    collection = database["dogs"]
    await collection.insert_one(body.model_dump()) 
    return {
        "message": "ok"
    }


@app.patch("/async/{id}")
async def async_mongo_update(body: DogSchema, id: str = Path(...)):
    try:
        obj_id = ObjectId(id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid ObjectId")
    database = async_client["dogs_database"]
    collection = database["dogs"]
    await collection.update_one(
        {"_id": obj_id},
        {"$set": body.model_dump()}
    )
    return {
        "message": "ok"
    }


@app.delete("/async/{id}")
async def async_mongo_delete(id: str = Path(...)):
    try:
        obj_id = ObjectId(id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid ObjectId")
    database = async_client["dogs_database"]
    collection = database["dogs"]
    await collection.delete_one(
        {"_id": obj_id}
    )
    return {
        "message": "ok"
    }


@app.get("/async/{id}")
async def async_mongo_get_one(id: str = Path(...)):
    try:
        obj_id = ObjectId(id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid ObjectId")
    database = async_client["dogs_database"]
    collection = database["dogs"]
    dog = await collection.find_one(
        {"_id": obj_id}
    )
    return {
        "dog": serialize_dog(dog)
    }

