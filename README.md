# Uptime Monitor

A web app that checks whether websites are up and shows the results on a dashboard.

**Live demo:** https://uptime-monitor-i4k5.onrender.com/dashboard

## Features
- Add website URLs to monitor
- Automatic checks every 5 minutes
- Status and response time on a dashboard
- Email alert when a website goes down

## Tech stack
Python, FastAPI, SQLite, APScheduler, HTML/JavaScript

## Run locally
    cd backend
    pip install -r requirements.txt
    uvicorn app.main:app --reload

## Limitations
The free hosting sleeps when idle, and data resets on restart.