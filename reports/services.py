# Communication avec accounts_service (PC 1)
import requests
from django.conf import settings
from rest_framework_simplejwt.tokens import AccessToken
from rest_framework_simplejwt.exceptions import TokenError

ACCOUNTS_URL = getattr(settings, "ACCOUNTS_SERVICE_URL", "http://127.0.0.1:8000")


def login_to_accounts(username, password):
    """Envoie username/password à accounts_service et retourne les tokens, ou None."""
    try:
        r = requests.post(
            f"{ACCOUNTS_URL}/api/auth/login/",
            json={"username": username, "password": password},
            timeout=5,
        )
    except requests.RequestException:
        raise ConnectionError("accounts_service injoignable")
    if r.status_code == 200:
        return r.json()  # {"access": ..., "refresh": ...}
    return None


def read_token(access):
    """Vérifie la signature du JWT (même SIGNING_KEY) et retourne ses données."""
    try:
        t = AccessToken(access)
        return {"user_id": t["user_id"], "role": t.get("role")}
    except TokenError:
        return None
