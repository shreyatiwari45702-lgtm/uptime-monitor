from apscheduler.schedulers.background import BackgroundScheduler

from app.alerts import send_alert
from app.checker import check_url
from app.database import get_last_status, get_urls, save_result


def check_all():
    for url in get_urls():
        # Naya result save karne se pehle purana status lo
        last_status = get_last_status(url)

        status, response_time = check_url(url)
        save_result(url, status, response_time)
        print(url, status, response_time)

        # Sirf tab mail jab site abhi-abhi DOWN hui ho
        if status == "DOWN" and last_status != "DOWN":
            send_alert(url)


scheduler = BackgroundScheduler()
scheduler.add_job(check_all, "interval", minutes=5)