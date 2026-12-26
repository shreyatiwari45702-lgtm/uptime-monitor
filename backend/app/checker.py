import requests


def check_url(url):
    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException:
        # Website tak pahunch hi nahi paaye
        return "DOWN", None

    response_time = round(response.elapsed.total_seconds(), 2)

    if response.status_code < 400:
        return "UP", response_time
    return "DOWN", response_time


# Ye hissa tabhi chalta hai jab is file ko direct run karo
if __name__ == "__main__":
    print(check_url("https://google.com"))
    print(check_url("https://ye-site-nahi-hai.invalid"))