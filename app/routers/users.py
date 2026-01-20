from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def get_users():
    return [{"id": 1, "email": "admin@buku.com"}]

@router.post("/")
def create_user():
    return {"message": "User berhasil dibuat (dummy)"}