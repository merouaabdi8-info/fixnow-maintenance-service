from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_page, name='register_page'),
    path('login/', views.login_page, name='login_page'),
    path('profile/', views.profile_page, name='profile_page'),
    path('logout/', views.logout_page, name='logout_page'),
    path('users/', views.users_list, name='users_list'),
    path('users/new/', views.user_create, name='user_create'),
]