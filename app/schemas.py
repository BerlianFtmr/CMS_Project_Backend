from pydantic import BaseModel, EmailStr
from typing import Optional, List, Literal
from datetime import datetime

# --- SCHEMAS UNTUK USER ---
class UserBase(BaseModel):
    email: EmailStr
    nama: str
    telepon: Optional[str] = None
    role: Literal["admin", "customer"] = "customer"

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    email: EmailStr
    password: str

# --- SCHEMAS UNTUK GENRE (Ini yang tadi Error) ---
class GenreBase(BaseModel):
    nama_genre: str

class GenreResponse(GenreBase):
    id: int
    class Config:
        from_attributes = True

# --- SCHEMAS UNTUK AUTHOR ---
class AuthorBase(BaseModel):
    nama_penulis: str

class AuthorResponse(AuthorBase):
    id: int
    class Config:
        from_attributes = True

# --- SCHEMAS UNTUK BUKU ---
class BookBase(BaseModel):
    judul: str
    isbn: Optional[str] = None
    harga: float
    stok: int = 0
    deskripsi: Optional[str] = None

class BookCreate(BookBase):
    penulis_id: int
    genre_id: Optional[int] = None

class BookResponse(BookBase):
    id: int
    created_at: datetime
    # Nested schemas (memanggil schema di atas)
    penulis: Optional[AuthorResponse]
    genre: Optional[GenreResponse]

    class Config:
        from_attributes = True

# --- SCHEMAS UNTUK CART ---
class CartItemCreate(BaseModel):
    buku_id: int
    quantity: int = 1

class CartItemResponse(BaseModel):
    id: int
    quantity: int
    buku: BookResponse

    class Config:
        from_attributes = True

# --- SCHEMAS UNTUK ORDER ---
class OrderItemResponse(BaseModel):
    judul_buku: str
    harga_satuan: float
    quantity: int
    class Config:
        from_attributes = True

class OrderCreate(BaseModel):
    alamat_pengiriman: str

class OrderResponse(BaseModel):
    id: int
    order_number: str
    total_harga: float
    status_order: str
    status_pembayaran: str
    created_at: datetime
    items: List[OrderItemResponse]

    class Config:
        from_attributes = True