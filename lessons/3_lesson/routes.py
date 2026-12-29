from fastapi import APIRouter

router = APIRouter(prefix="/api", tags=["api"])


@router.get("/")
def hello():
    return {"message": "Hello World"}