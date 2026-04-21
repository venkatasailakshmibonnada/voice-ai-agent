from fastapi import FastAPI
from backend.routes.voice_routes import router

app = FastAPI(title="Voice AI Agent")

app.include_router(router)