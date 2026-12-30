import os

import requests


def send_alert(url):
    # Key code me nahi likhte, environment se lete hain
    api_key = os.getenv("RESEND_API_KEY")
    to_email = os.getenv("ALERT_EMAIL")
    if not api_key or not to_email:
        print("Email settings nahi mili, alert skip")
        return

    try:
        response = requests.post(
            "https://api.resend.com/emails",
            headers={"Authorization": f"Bearer {api_key}"},
            json={
                "from": "onboarding@resend.dev",
                "to": [to_email],
                "subject": "Website DOWN hai",
                "text": f"{url} abhi nahi khul rahi.",
            },
            timeout=10,
        )
        print("Email response:", response.status_code, response.text)
    except requests.RequestException as error:
        print("Email nahi gaya:", error)