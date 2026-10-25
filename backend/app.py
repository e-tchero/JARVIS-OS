from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from backend.routers import api
import uvicorn
import webbrowser
import os

app = FastAPI(title="Jarvis OS")

app.add_middleware(
    CORSMiddleware,
    # The app serves its own frontend, so only the origins it is reached on
    # are allowed. Wildcard origins with credentials are rejected by browsers
    # and let any page drive this API.
    allow_origins=[
        "http://127.0.0.1:8000",
        "http://localhost:8000",
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

app.include_router(api.router, prefix="/api")

# Serve frontend
# Ensure the directory exists
os.makedirs("frontend", exist_ok=True)
app.mount("/", StaticFiles(directory="frontend", html=True), name="static")

def start():
    # Auto-open browser
    webbrowser.open("http://127.0.0.1:8000")
    uvicorn.run(app, host="127.0.0.1", port=8000)

if __name__ == "__main__":
    start()
