from fastapi import FastAPI
from database import engine, Base
from auth import router as auth_router
from tasks import router as tasks_router
from users import router as users_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Manager API")

app.include_router(auth_router)
app.include_router(tasks_router)
app.include_router(users_router)


@app.get("/")
def root():
    return {"status": "API is running successfully"}
