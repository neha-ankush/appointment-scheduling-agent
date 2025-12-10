from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api import chat, calendly_integration

app = FastAPI(title="Appointment Scheduling Agent (Backend)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(calendly_integration.router, prefix="/api/calendly", tags=["calendly"])
app.include_router(chat.router, prefix="/api", tags=["chat"])

@app.get("/")
async def root():
    return {"message": "Appointment Scheduling Agent backend. See /docs for API."}
