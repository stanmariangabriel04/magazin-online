"""Punctul de intrare al aplicației: creează aplicația FastAPI și leagă routerele."""
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from .database import Base, engine
from .routers import auth, categories, products


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)  # creează tabelele dacă nu există
    yield


app = FastAPI(
    title="Magazin online API",
    description="REST API pentru proiectul de la Proiect III (Raport 2: implementare minimală).",
    version="0.2.0",
    lifespan=lifespan,
)

# CORS: permite SPA-ului (Vite rulează pe portul 5173) să apeleze API-ul din browser
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"http://(localhost|127\.0\.0\.1):\d+",
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(RequestValidationError)
async def validation_error_handler(request: Request, exc: RequestValidationError):
    """Date invalide => 400"""
    return JSONResponse(status_code=400, content={"detail": jsonable_encoder(exc.errors())})


app.include_router(auth.router)
app.include_router(categories.router)
app.include_router(products.router)


@app.get("/", tags=["General"])
def root():
    return {"message": "Magazin online API. Documentația: /docs"}
