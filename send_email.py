import os, sys, requests

resp = requests.post(
    "https://api.resend.com/emails",
    headers={"Authorization": f"Bearer {os.environ['RESEND_API_KEY']}"},
    json={
        "from": "Weather Bot <onboarding@resend.dev>",
        "to": os.environ["TO_EMAIL"],
        "subject": sys.argv[1],
        "text": sys.argv[2],
    },
)
print(resp.status_code, resp.text)   # shows up in the run log
resp.raise_for_status()
print("sent")
