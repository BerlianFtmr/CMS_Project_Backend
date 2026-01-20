from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session
from typing import List, Optional
from .. import models, schemas
from ..database import get_db

router = APIRouter()

# --- GET ALL BOOKS (Bisa filter by genre/penulis) ---
@router.get("/", response_model=List[schemas.BookResponse])
def get_books(
    db: Session = Depends(get_db), 
    limit: int = 10, 
    skip: int = 0,
    search: Optional[str] = "",
    genre_id: Optional[int] = None
):
    # Query dasar
    query = db.query(models.Book)
    
    # Filter Search Judul
    if search:
        query = query.filter(models.Book.judul.contains(search))
    
    # Filter Genre
    if genre_id:
        query = query.filter(models.Book.genre_id == genre_id)

    books = query.limit(limit).offset(skip).all()
    return books

# --- CREATE BOOK (Sesuai Spec Baru) ---
@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.BookResponse)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    
    # 1. Cek apakah Penulis ada?
    check_author = db.query(models.Author).filter(models.Author.id == book.penulis_id).first()
    if not check_author:
        raise HTTPException(status_code=404, detail=f"Penulis dengan id {book.penulis_id} tidak ditemukan")

    # 2. Cek apakah Genre ada? (Jika diisi)
    if book.genre_id:
        check_genre = db.query(models.Genre).filter(models.Genre.id == book.genre_id).first()
        if not check_genre:
            raise HTTPException(status_code=404, detail=f"Genre dengan id {book.genre_id} tidak ditemukan")

    # 3. Simpan Buku
    new_book = models.Book(**book.dict())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

# --- GET ONE BOOK ---
@router.get("/{id}", response_model=schemas.BookResponse)
def get_book(id: int, db: Session = Depends(get_db)):
    book = db.query(models.Book).filter(models.Book.id == id).first()
    if not book:
        raise HTTPException(status_code=404, detail=f"Buku id {id} tidak ditemukan")
    return book

# --- DELETE BOOK ---
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(id: int, db: Session = Depends(get_db)):
    book_query = db.query(models.Book).filter(models.Book.id == id)
    if book_query.first() == None:
        raise HTTPException(status_code=404, detail="Buku tidak ditemukan")
    
    book_query.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)