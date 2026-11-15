from fastapi import FastAPI
from fastapi.responses import FileResponse, RedirectResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api.api import router as api_router
import pathlib

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return RedirectResponse(url="/clients")


BASE_DIR = pathlib.Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR / "frontend"

app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR / "static"),
    name="static"
)


@app.get("/clients")
async def clients():
    return FileResponse(FRONTEND_DIR / "pages" / "clients.html")


@app.get("/visits")
async def clients():
    return FileResponse(FRONTEND_DIR / "pages" / "visits.html")


@app.get("/subscriptions")
async def subscriptions():
    return FileResponse(FRONTEND_DIR / "pages" / "subscriptions.html")


@app.get("/summary")
async def summary():
    return FileResponse(FRONTEND_DIR / "pages" / "summary.html")

app.include_router(
    api_router,
    prefix="/api"
)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)