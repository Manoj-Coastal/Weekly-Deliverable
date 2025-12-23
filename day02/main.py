from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models, schemas, crud, auth

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user.username, user.password)


@app.post("/login", response_model=schemas.Token)
def login(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.username == user.username).first()
    if not db_user or not auth.verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = auth.create_token({"sub": db_user.username})
    return {"access_token": token, "token_type": "bearer"}


@app.post("/books")
def add_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    return crud.create_book(db, book)


@app.get("/books")
def get_books(limit: int = 5, offset: int = 0, db: Session = Depends(get_db)):
    return db.query(models.Book).limit(limit).offset(offset).all()


@app.put("/books/{book_id}/buy")
def buy_book(book_id: int, quantity: int, db: Session = Depends(get_db)):
    return crud.update_stock(db, book_id, quantity)
