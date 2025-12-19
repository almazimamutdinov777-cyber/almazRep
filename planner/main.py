from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from contextlib import asynccontextmanager
from database.connection import init_mongodb
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from routes.users import user_router
from routes.events import event_router

import uvicorn

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await init_mongodb()
    print("Application started")
    yield
    # Shutdown
    print("Application shutdown")

app = FastAPI(lifespan=lifespan)

# Регистрация маршрутов
app.include_router(user_router, prefix="/user")
app.include_router(event_router, prefix="/event")

@app.get("/")
async def home():
    return RedirectResponse(url="/event/")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8080, reload=True)