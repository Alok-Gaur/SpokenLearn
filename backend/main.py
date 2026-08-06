from fastapi import FastAPI
from api.router import router as api_router
from database.models import configure


async def on_start_up():
    configure()

app = FastAPI(
    title="SpokenLearn",
    version="1",
    on_startup=[on_start_up]
)


app.include_router(api_router)



