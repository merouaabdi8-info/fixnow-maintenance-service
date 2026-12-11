from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import StudentRegisterForm


def register_page(request):
    if request.method == 'POST':
        form = StudentRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created. You can log in now.')
            return redirect('login_page')
    else:
        form = StudentRegisterForm()
    return render(request, 'web/register.html', {'form': form})


def login_page(request):
    if request.method == 'POST':
        user = authenticate(request,
                            username=request.POST.get('username'),
                            password=request.POST.get('password'))
        if user:
            login(request, user)
            return redirect('profile_page')
        messages.error(request, 'Invalid username or password.')
    return render(request, 'web/login.html')


@login_required
def profile_page(request):
    return render(request, 'web/profile.html', {'user_obj': request.user})


def logout_page(request):
    logout(request)
    return redirect('login_page')
from django.core.exceptions import PermissionDenied
from accounts.models import CustomUser
from .forms import AdminCreateUserForm


def admin1_required(view):
    @login_required
    def wrapper(request, *args, **kwargs):
        if request.user.role != CustomUser.Role.ADMIN_1:
            raise PermissionDenied
        return view(request, *args, **kwargs)
    return wrapper


@admin1_required
def users_list(request):
    users = CustomUser.objects.all().order_by('id')
    return render(request, 'web/users_list.html', {'users': users})


@admin1_required
def user_create(request):
    if request.method == 'POST':
        form = AdminCreateUserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'User created.')
            return redirect('users_list')
    else:
        form = AdminCreateUserForm()
    return render(request, 'web/user_create.html', {'form': form})