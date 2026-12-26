from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from app.checker import check_url
from app.database import add_url, get_results, get_urls, save_result
from app.scheduler import scheduler


@asynccontextmanager
async def lifespan(app):
    scheduler.start()      # server chalu hote hi
    yield
    scheduler.shutdown()   # server band hote hi


app = FastAPI(title="Uptime Monitor", lifespan=lifespan)


@app.get("/")
def home():
    return {"message": "Uptime Monitor is running"}


@app.get("/check")
def check(url: str):
    status, response_time = check_url(url)
    save_result(url, status, response_time)
    return {"url": url, "status": status, "response_time": response_time}


@app.get("/results")
def results():
    return get_results()


@app.post("/add")
def add(url: str):
    if not url.startswith(("http://", "https://")):
        return {"error": "URL http:// ya https:// se shuru hona chahiye"}
    add_url(url)
    return {"monitoring": get_urls()}


@app.get("/dashboard")
def dashboard():
    return FileResponse(Path(__file__).parent / "dashboard.html")