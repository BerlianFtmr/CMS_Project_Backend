from fastapi import APIRouter, status

router = APIRouter()

@router.post("/login", status_code=status.HTTP_200_OK)
def login():
    # Nanti kita isi logika login di sini
    return {"message": "Ini endpoint Login (Belum ada logika token)"}