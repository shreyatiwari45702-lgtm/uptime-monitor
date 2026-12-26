from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.checker import check_url
from app.database import get_results, save_result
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