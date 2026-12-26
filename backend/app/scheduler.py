from apscheduler.schedulers.background import BackgroundScheduler

from app.checker import check_url
from app.database import get_urls,save_result




def check_all():
    for url in get_urls():
        status, response_time = check_url(url)
        save_result(url, status, response_time)
        print(url, status, response_time)


scheduler = BackgroundScheduler()
scheduler.add_job(check_all, "interval", minutes=5)