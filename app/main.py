from fastapi import FastAPI

app = FastAPI(title="Employee Management API")

@app.get("/")
def home():
    return {"message": "API is running successfully"}