from fastapi import APIRouter, FastAPI


posts_router = APIRouter(prefix="/posts")


@posts_router.get("/health")
async def posts_health():
    return {"module": "posts"}


categories_router = APIRouter(prefix="/categories")


@categories_router.get("/health")
async def categories_health():
    return {"module": "categories"}


app = FastAPI()

app.include_router(posts_router)
app.include_router(categories_router)
