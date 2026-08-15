from fastapi import FastAPI
from api.router import router as api_router
from database.models import configure
from core.middleware import register_middlewares


async def on_start_up():
    configure()

app = FastAPI(
    title="SpokenLearn",
    version="1",
    on_startup=[on_start_up],
)
register_middlewares(app)

app.include_router(api_router)



