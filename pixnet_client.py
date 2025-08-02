import requests
import os

PIXNET_LOGIN_URL = "https://user.pixnet.net/login"
PIXNET_POST_URL = "https://emma.pixnet.cc/blog/articles"

def login_and_post(title, content):
    accounts = os.getenv("PIXNET_ACCOUNTS", "email1:pass1,email2:pass2").split(",")

    for acc in accounts:
        email, password = acc.split(":")
        session = requests.Session()
        payload = {"username": email, "password": password}
        session.post(PIXNET_LOGIN_URL, data=payload)

        post_data = {"title": title, "body": content, "public": 1}
        res = session.post(PIXNET_POST_URL, data=post_data)

        print(f"Posted for {email}: {res.status_code}")