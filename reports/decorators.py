from functools import wraps
from django.shortcuts import redirect
from .services import read_token


def jwt_login_required(view):
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        data = read_token(request.session.get("access", ""))
        if not data:
            request.session.flush()
            return redirect("web_login")
        request.jwt_user = data  # {"user_id": ..., "role": "STUDENT" | "ADMIN_1" | "ADMIN_2"}
        return view(request, *args, **kwargs)
    return wrapper
