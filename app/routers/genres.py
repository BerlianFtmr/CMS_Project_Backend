from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def get_genres():
    return []

@router.post("/")
def create_genre():
    return {"message": "Genre created successfully (dummy)"}