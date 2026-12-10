from django.urls import path
from . import web_views as v

urlpatterns = [
    path("login/", v.web_login, name="web_login"),
    path("logout/", v.web_logout, name="web_logout"),
    path("", v.report_list, name="report_list"),
    path("new/", v.report_create, name="report_create"),
    path("<int:pk>/", v.report_detail, name="report_detail"),
]
