from fastapi import FastAPI
from redis_client import redis_client
import json

app = FastAPI()

users_db = [
    {"id": 1, "name": "Manoj"},
    {"id": 2, "name": "Alex"}
]

@app.get("/users")
def get_users():
    cached_users = redis_client.get("users")

    if cached_users:
        return {
            "source": "redis-cache",
            "data": json.loads(cached_users)
        }

    redis_client.set("users", json.dumps(users_db), ex=60)

    return {
        "source": "database",
        "data": users_db
    }

# Optimized product listing with Redis caching
# @app.get("/products")
# def get_products():
#     cache = redis_client.get("products")

#     if cache:
#         return {"cached": True, "data": json.loads(cache)}

#     products = [
#         {"id": 1, "name": "Laptop"},
#         {"id": 2, "name": "Phone"}
#     ]

#     redis_client.set("products", json.dumps(products), ex=120)

#     return {"cached": False, "data": products}