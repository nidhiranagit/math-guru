from pathlib import Path
from dotenv import load_dotenv
load_dotenv(Path(__file__).resolve().parent.parent / ".env", override=True)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes.curriculum import router as curriculum_router
from backend.routes.quiz import router as quiz_router
from backend.routes.enhance import router as enhance_router
from backend.config import (
    APP_TITLE, APP_DESCRIPTION,
    CORS_ORIGINS, CORS_ALLOW_CREDENTIALS, CORS_ALLOW_METHODS, CORS_ALLOW_HEADERS,
)

app = FastAPI(title=APP_TITLE, description=APP_DESCRIPTION)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=CORS_ALLOW_CREDENTIALS,
    allow_methods=CORS_ALLOW_METHODS,
    allow_headers=CORS_ALLOW_HEADERS,
)

app.include_router(curriculum_router)
app.include_router(quiz_router)
app.include_router(enhance_router)


@app.get("/")
def root():
    return {"message": "Math Guru API is running"}
