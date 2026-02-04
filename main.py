from fastapi import FastAPI
from database import engine
import models

from users import router as user_router
from tasks import router as task_router


from fastapi import FastAPI
from auth import router as auth_router

app = FastAPI()

app.include_router(auth_router)


models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user_router)
app.include_router(task_router)


@app.get("/")
def root():
    return {"status": "OK"}
