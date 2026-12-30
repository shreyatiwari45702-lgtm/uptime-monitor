import sqlite3
from datetime import datetime, timedelta, timezone

from app.checker import check_url

DB_NAME = "monitor.db"
IST = timezone(timedelta(hours=5, minutes=30))


def save_result(url, status, response_time):
    conn = sqlite3.connect(DB_NAME)

    # Table pehli baar banegi, baad me wahi use hogi
    conn.execute(
        "CREATE TABLE IF NOT EXISTS checks "
        "(url TEXT, status TEXT, response_time REAL, checked_at TEXT)"
    )

    checked_at = datetime.now(IST).strftime("%d-%m-%Y %I:%M:%S %p")
    conn.execute(
        "INSERT INTO checks VALUES (?, ?, ?, ?)",
        (url, status, response_time, checked_at),
    )
    conn.commit()
    conn.close()


def get_results():
    conn = sqlite3.connect(DB_NAME)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS checks "
        "(url TEXT, status TEXT, response_time REAL, checked_at TEXT)"
    )
    rows = conn.execute("SELECT * FROM checks").fetchall()
    conn.close()
    return rows

def create_url_table(conn):
    conn.execute("CREATE TABLE IF NOT EXISTS urls (url TEXT UNIQUE)")


def add_url(url):
    conn = sqlite3.connect(DB_NAME)
    create_url_table(conn)
    # Same URL dobara add nahi hoga
    conn.execute("INSERT OR IGNORE INTO urls VALUES (?)", (url,))
    conn.commit()
    conn.close()


def get_urls():
    conn = sqlite3.connect(DB_NAME)
    create_url_table(conn)
    rows = conn.execute("SELECT url FROM urls").fetchall()
    conn.close()
    return [row[0] for row in rows]
def get_last_status(url):
    conn = sqlite3.connect(DB_NAME)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS checks "
        "(url TEXT, status TEXT, response_time REAL, checked_at TEXT)"
    )
    row = conn.execute(
        "SELECT status FROM checks WHERE url = ? ORDER BY rowid DESC LIMIT 1",
        (url,),
    ).fetchone()
    conn.close()
    return row[0] if row else None
if __name__ == "__main__":
    url = "https://google.com"
    status, response_time = check_url(url)
    save_result(url, status, response_time)

    for row in get_results():
        print(row)