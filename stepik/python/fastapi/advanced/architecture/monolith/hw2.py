from fastapi import APIRouter, FastAPI

router = APIRouter(prefix="/posts")


@router.post("/")
async def create_post(post: dict):
    return {"id": 1, **post}


app = FastAPI()
app.include_router(router)
