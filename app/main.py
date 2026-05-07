from fastapi import FastAPI
from app.routers.chat import router as chat_router

app = FastAPI(
    title="AI Customer Service Agent",
    version="1.0.0"
)

app.include_router(chat_router)

@app.get("/")
async def root():
    return {
        "status": "running",
        "system": "multi-agent-customer-service"
    }