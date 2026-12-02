from fastapi import FastAPI

app = FastAPI(title="Uptime Monitor")


@app.get("/")
def home():
    return {"message": "Uptime Monitor is running"}