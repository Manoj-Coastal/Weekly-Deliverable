from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from bson import ObjectId
from datetime import datetime
from db import products, comments

app = FastAPI()

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/products")
def create_product(data: dict):
    data["is_deleted"] = False
    products.insert_one(data)
    return {"message": "Product added"}


@app.get("/products/search")
def search_products(q: str):
    result = products.find({
        "name": {"$regex": q, "$options": "i"},
        "is_deleted": False
    })
    output = []
    for p in result:
        p["_id"] = str(p["_id"])
        output.append(p)
    return output


@app.put("/products/{id}")
def update_product(id: str, data: dict):
    products.update_one(
        {"_id": ObjectId(id)},
        {"$set": data}
    )
    return {"message": "Product updated"}


@app.delete("/products/{id}")
def soft_delete(id: str):
    products.update_one(
        {"_id": ObjectId(id)},
        {
            "$set": {
                "is_deleted": True,
                "deleted_at": datetime.utcnow()
            }
        }
    )
    return {"message": "Product deleted"}


@app.post("/comments")
def add_comment(data: dict):
    comments.insert_one({
        "product_id": data["product_id"],
        "comment": data["comment"],
        "replies": []
    })
    return {"message": "Comment added"}

# ----------------- ADD REPLY -----------------
@app.post("/comments/{id}/reply")
def add_reply(id: str, data: dict):
    comments.update_one(
        {"_id": ObjectId(id)},
        {"$push": {"replies": data}}
    )
    return {"message": "Reply added"}
