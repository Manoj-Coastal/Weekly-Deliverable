from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import get_db

app = FastAPI(title="Product Metadata API")

@app.post("/products")
def create_product(product: dict, db: Session = Depends(get_db)):
    query = text("""
        INSERT INTO products (name, price, metadata)
        VALUES (:name, :price, :metadata)
        RETURNING id
    """)
    result = db.execute(query, product)
    db.commit()
    return {"product_id": result.fetchone()[0]}

@app.get("/products/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):
    query = text("""
        SELECT id, name, price, metadata
        FROM products
        WHERE id = :id
    """)
    product = db.execute(query, {"id": product_id}).fetchone()
    return dict(product)
