from fastapi import FastAPI
from app.routers.chat import router as chat_router

app = FastAPI(title="Multi-Agent Customer Service")

app.include_router(chat_router)

@app.get("/")
async def root():
    return {"status": "running"}