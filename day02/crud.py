from sqlalchemy.orm import Session
from app import models, auth

def create_user(db: Session, username: str, password: str):
    user = models.User(
        username=username,
        password=auth.hash_password(password)
    )
    db.add(user)
    db.commit()
    return user


def create_book(db: Session, book):
    new_book = models.Book(**book.dict())
    db.add(new_book)
    db.commit()
    return new_book


def update_stock(db: Session, book_id: int, quantity: int):
    book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if book.stock < quantity:
        raise Exception("Insufficient stock")

    book.stock -= quantity
    db.commit()
    return book
