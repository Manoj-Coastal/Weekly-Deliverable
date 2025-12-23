from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["day3_db"]

products = db["products"]
comments = db["comments"]
