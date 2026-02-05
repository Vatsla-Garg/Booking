from fastapi import FastAPI
from router import user
from router import manager

app = FastAPI()
app.include_router(user.router)
app.include_router(manager.router)

@app.get("/")

def read_root():
    return {"message": "Hello World"}