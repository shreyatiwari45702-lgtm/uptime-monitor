import sqlite3
from datetime import datetime

from app.checker import check_url

DB_NAME = "monitor.db"


def save_result(url, status, response_time):
    conn = sqlite3.connect(DB_NAME)

    # Table pehli baar banegi, baad me wahi use hogi
    conn.execute(
        "CREATE TABLE IF NOT EXISTS checks "
        "(url TEXT, status TEXT, response_time REAL, checked_at TEXT)"
    )

    checked_at = datetime.now().isoformat(timespec="seconds")
    conn.execute(
        "INSERT INTO checks VALUES (?, ?, ?, ?)",
        (url, status, response_time, checked_at),
    )
    conn.commit()
    conn.close()


def get_results():
    conn = sqlite3.connect(DB_NAME)
    rows = conn.execute("SELECT * FROM checks").fetchall()
    conn.close()
    return rows


if __name__ == "__main__":
    url = "https://google.com"
    status, response_time = check_url(url)
    save_result(url, status, response_time)

    for row in get_results():
        print(row)