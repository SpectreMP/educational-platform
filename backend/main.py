"""
FastAPI application entry point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from app.core.config import CORS_ORIGINS, THUMBNAIL_DIR, ENVIRONMENT
from app.core.create_tables import create_tables
from app.api import auth, files, users, courses


async def lifespan(app: FastAPI):
    create_tables()
    yield

# Disable OpenAPI docs in production
docs_url = None if ENVIRONMENT == "production" else "/docs"
redoc_url = None if ENVIRONMENT == "production" else "/redoc"

app = FastAPI(
    title="Backend API",
    root_path="/api",
    lifespan=lifespan,
    docs_url=docs_url,
    redoc_url=redoc_url
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define uploads directory path
UPLOADS_DIR = os.path.join(os.getcwd(), "static", "uploads")
COURSE_IMAGES_DIR = os.path.join(UPLOADS_DIR, "course_images")
os.makedirs(COURSE_IMAGES_DIR, exist_ok=True)

# Static files for thumbnails
if THUMBNAIL_DIR:
    os.makedirs(THUMBNAIL_DIR, exist_ok=True)
    app.mount("/thumbnails", StaticFiles(directory=THUMBNAIL_DIR), name="thumbnails")

# Static files for course images
app.mount("/static", StaticFiles(directory=os.path.join(os.getcwd(),
          "static")), name="static")

# Include routers
app.include_router(auth.router, tags=["auth"])
app.include_router(files.router, tags=["files"])
app.include_router(users.router, tags=["users"])
app.include_router(courses.router, tags=["courses"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
