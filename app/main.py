from fastapi import FastAPI

from .config import settings
from .database import engine
from . import models
from .routers import auth,user


models.Base.metadata.create_all(bind=engine)
app = FastAPI()


app.include_router(user.router)
app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "Hello World pushing out to ubuntu","a":settings.database_hostname}