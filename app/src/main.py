# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from views import api

app = FastAPI(
    title="What's My Size?",
    version="2.0.0",
)

# Allow frontend to communicate with backend (adjust origin if needed)
origins = ["*"]
# Set up CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,      # <- This allows all origins
    allow_credentials=True,
    allow_methods=["*"],      # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],      # Allow all headers
)
app.include_router(api)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="localhost",
        lifecycle="auto",
        limit_concurrency=10,
        limit_max_requests=10,
        port=8080,
        reload=True
    )