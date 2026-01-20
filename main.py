from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app import models
from app.database import engine
# Tambahkan import authors dan genres
from app.routers import auth, users, posts, authors, genres 

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="CMS E-Commerce Buku")

# ... (Middleware CORS biarkan sama) ...
origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- DAFTARKAN ROUTER DI SINI ---
app.include_router(auth.router, tags=["Authentication"])
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(authors.router, prefix="/authors", tags=["Authors (Master Data)"])
app.include_router(genres.router, prefix="/genres", tags=["Genres (Master Data)"])
app.include_router(posts.router, prefix="/books", tags=["Books (Catalog)"])

@app.get("/")
def read_root():
    return {"message": "API Toko Buku Berjalan!"}