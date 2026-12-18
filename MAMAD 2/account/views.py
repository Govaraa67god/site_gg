from django.shortcuts import render
from django.shortcuts import redirect
from django.contrib import messages
from django.contrib.auth import authenticate , login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.utils.http import url_has_allowed_host_and_scheme
from django.contrib.auth.forms import UserCreationForm
from .forms import myUserCreationForm
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash


from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.utils.http import url_has_allowed_host_and_scheme

def login_view(request):
    if request.method == 'POST' :
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username = username , password = password)

        next = request.POST.get('next') or request.GET.get('next')

        if user is not None:
            login(request , user)
            messages.success(request , 'Logged in successfully!')
            if next and url_has_allowed_host_and_scheme(next, 
            allowed_hosts=["127.0.0.1:8000", "www.digikala.com", "digikala.com"],
            require_https= False):
                return redirect(next)
            return redirect('products')
        
        else: 
            messages.error(request , 'Invalid username or password!')
            return render(request , 'account/login.html')
    return render(request , 'account/login.html')


def logout_view(request):
    logout(request)
    messages.success(request , 'Logged out successfully!')
    return redirect("products")

def signup_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("products")

        else:
            print("FORM ERRORS:", form.errors)

    else:
        form = UserCreationForm()

    return render(request, "account/signup.html", {"form": form})

@login_required
def change_password_view(request):
    if request.method == "POST":
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "mamad")
            update_session_auth_hash(request, request.user)
            return redirect("products")
    else:
        form = PasswordChangeForm(user=request.user)
    return render(request, "account/chang_password.html", {"form" : form})