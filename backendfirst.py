from fastapi import FastAPI
from pydantic import BaseModel
import json

app = FastAPI()

# Load database
with open("lab4.json", "r") as f:
    db = json.load(f)

def save_db():
    with open("lab4.json", "w") as f:
        json.dump(db, f, indent=4)

class Item(BaseModel):
    id: int
    name: str
    price: int

# GET all items
@app.get("/")
def home():
    return {"message": "API is working"}

@app.get("/items")
def get_items():
    return db

# get item by id
@app.get("/items/{item_id}")
def get_item(item_id: int):
    for item in db:
        if item["id"] == item_id:
            return item
    return {"error": "Item not found"}

# post add a new item

@app.post("/items")
def add_item(item: Item):
    db.append(item.dict())
    save_db()
    return {"message": "Item added successfully", "data": item}

#put update an item
@app.put("/items/{item_id}")
def update_item(item_id: int, updated_item: Item):
    for index, existing_item in enumerate(db):
        if existing_item["id"] == item_id:
            db[index] = updated_item.dict()
            save_db()
            return {"message": "Item updated successfully", "data": updated_item}
    return {"error": "Item not found"}

#delete an item
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for index, existing_item in enumerate(db):
        if existing_item["id"] == item_id:
            db.pop(index)
            save_db()
            return {"message": "Item deleted successfully"}
    return {"error": "Item not found"}
