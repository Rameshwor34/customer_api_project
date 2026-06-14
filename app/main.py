from fastapi import FastAPI
from app.database import engine, Base
from app.router import router
import app.models
Base.metadata.create_all(bind=engine)
app = FastAPI()
app.include_router(router)
@app.get("/")
def root():
    return {"message": "Customer API Running"}
