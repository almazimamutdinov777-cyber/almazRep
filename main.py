from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from contextlib import asynccontextmanager
from database.connection import conn
from routes.users import user_router
from routes.products import product_router
from routes.b import b_router

import uvicorn

@asynccontextmanager
async def lifespan(app: FastAPI):
    conn()
    yield

app = FastAPI(
    lifespan=lifespan,
    title="Furniture Store API",
    version="1.0.0"
)

# Регистрируем middleware для правильной обработки кодировки
@app.middleware("http")
async def add_charset_header(request, call_next):
    response = await call_next(request)
    response.headers["Content-Type"] = response.headers.get("Content-Type", "") + "; charset=utf-8"
    return response

# Register routes
app.include_router(user_router, prefix="/user")
app.include_router(product_router, prefix="/product")
app.include_router(b_router, prefix="/b")

@app.get("/")
async def home():
    return RedirectResponse(url="/product/")

@app.get("/health")
async def health_check():
    return {"status": "healthy", "database": "SQLite"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8080, reload=True)