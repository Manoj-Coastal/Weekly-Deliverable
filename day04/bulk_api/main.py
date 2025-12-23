from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import get_db

app = FastAPI(title="Bulk User Upload API")

@app.post("/users/bulk")
def bulk_insert_users(users: list[dict], db: Session = Depends(get_db)):
    query = text("""
        INSERT INTO users (name, email)
        VALUES (:name, :email)
    """)
    db.execute(query, users)
    db.commit()
    return {
        "message": "Users inserted successfully",
        "total_inserted": len(users)
    }
