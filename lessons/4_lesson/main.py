from fastapi import FastAPI
from database import engine, Base
import models

from routers import users, courses, tasks, attempts

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Learning Platform API")

app.include_router(users.router)
app.include_router(courses.router)
app.include_router(tasks.router)
app.include_router(attempts.router)


@app.get("/")
def root():
    return {"status": "ok", "docs": "/docs"}