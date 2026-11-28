from fastapi import APIRouter, FastAPI

router = APIRouter(
    prefix="/categories",
    tags=["categories"],
)


@router.get("/")
async def get_categories():
    return []


app = FastAPI()
app.include_router(router)
