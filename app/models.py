from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql.expression import text
from sqlalchemy.sql.sqltypes import TIMESTAMP
from .database import Base
import enum

# --- Enums untuk Status (Sesuai Spec) ---
class RoleEnum(str, enum.Enum):
    admin = "admin"
    customer = "customer"

class OrderStatus(str, enum.Enum):
    pending = "pending"
    processed = "processed"
    shipped = "shipped"
    delivered = "delivered"
    cancelled = "cancelled"

class PaymentStatus(str, enum.Enum):
    pending = "pending"
    paid = "paid"
    failed = "failed"

# --- Tabel Users ---
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, nullable=False)
    nama = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    password = Column(String, nullable=False)
    telepon = Column(String, nullable=True)
    role = Column(String, default="customer") # Bisa pakai Enum jika database support
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('CURRENT_TIMESTAMP'))

# --- Tabel Pendukung (Genre & Author) ---
class Genre(Base):
    __tablename__ = "genres"
    id = Column(Integer, primary_key=True, nullable=False)
    nama_genre = Column(String, nullable=False, unique=True)

class Author(Base):
    __tablename__ = "authors"
    id = Column(Integer, primary_key=True, nullable=False)
    nama_penulis = Column(String, nullable=False)

# --- Tabel Buku (Updated) ---
class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, nullable=False)
    judul = Column(String, nullable=False)
    isbn = Column(String, nullable=True)
    harga = Column(Float, nullable=False)
    stok = Column(Integer, default=0)
    deskripsi = Column(String, nullable=True)
    
    # Foreign Keys (Menghubungkan ke tabel lain)
    penulis_id = Column(Integer, ForeignKey("authors.id", ondelete="CASCADE"), nullable=False)
    genre_id = Column(Integer, ForeignKey("genres.id", ondelete="SET NULL"), nullable=True)
    
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('CURRENT_TIMESTAMP'))

    # Relationships (Agar bisa dipanggil di kode Python: book.penulis.nama_penulis)
    penulis = relationship("Author")
    genre = relationship("Genre")

# --- Tabel Keranjang (Cart) ---
class CartItem(Base):
    __tablename__ = "cart_items"

    id = Column(Integer, primary_key=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    buku_id = Column(Integer, ForeignKey("books.id", ondelete="CASCADE"), nullable=False)
    quantity = Column(Integer, default=1)
    
    user = relationship("User")
    buku = relationship("Book")

# --- Tabel Order (Pesanan) ---
class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, nullable=False)
    order_number = Column(String, unique=True, nullable=False) # Contoh: ORD-2023-001
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    
    total_harga = Column(Float, nullable=False)
    alamat_pengiriman = Column(String, nullable=False)
    
    status_order = Column(String, default="pending") 
    status_pembayaran = Column(String, default="pending")
    
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('CURRENT_TIMESTAMP'))

    items = relationship("OrderItem", back_populates="order")

class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, nullable=False)
    order_id = Column(Integer, ForeignKey("orders.id", ondelete="CASCADE"), nullable=False)
    buku_id = Column(Integer, ForeignKey("books.id"), nullable=False)
    judul_buku = Column(String, nullable=False) # Disimpan snapshot judul saat beli
    harga_satuan = Column(Float, nullable=False) # Disimpan snapshot harga saat beli
    quantity = Column(Integer, nullable=False)

    order = relationship("Order", back_populates="items")