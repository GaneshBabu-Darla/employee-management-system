from fastapi import FastAPI
from app.database import client
app = FastAPI(title="Employee Management API")

@app.get("/")
def home():
    return {"message": "API is running successfully"}

@app.get("/health")
async def health_check():
    await client.admin.command("ping")
    return {"status": "MongoDB connected"}