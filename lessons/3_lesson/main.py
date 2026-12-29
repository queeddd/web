from fastapi import FastAPI
from routes import router

app = FastAPI(title="Hello API")
app.include_router(router)