from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Menentukan nama file database fisik
# Nanti akan otomatis muncul file 'cms_book.db' di folder utama saat dijalankan
SQLALCHEMY_DATABASE_URL = "sqlite:///./cms_book.db"

# 2. Membuat Engine (Mesin penghubung)
# 'check_same_thread': False diperlukan khusus hanya untuk SQLite
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# 3. Membuat Sesi
# Setiap kali ada request (misal user login), kita pakai session ini
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Base Class
# Semua model (tabel) nanti akan mewarisi class ini
Base = declarative_base()

# 5. Dependency (Wajib ada untuk dipakai di router/main.py)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()