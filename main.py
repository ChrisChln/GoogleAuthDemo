from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from user_controller import router as user_router
from database_client import DatabaseClient
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(title="TranslatAR Auth Demo")

app.mount("/static", StaticFiles(directory="static"), name="static")

db_client = DatabaseClient(os.getenv("MONGO_URI"))
app.state.db = db_client

app.include_router(user_router, prefix="/auth")

@app.get("/")
def home():
    return {"message": "TranslatAR Google Auth Demo is running"}