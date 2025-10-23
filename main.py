from fastapi import FastAPI
from database import Base, engine 
from routes import product

Base.metadata.create_all(bind=engine)
app = FastAPI()
app.include_router(product.router)
@app.get("/")
def read_root():
    return {"message" : "Welcome to the POS Cuan API"}