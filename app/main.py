from fastapi import FastAPI

from app.discord.interactions import router

app = FastAPI()

app.include_router(router)
