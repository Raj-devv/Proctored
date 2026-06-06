from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import UserProfile

def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {"message": "Username already exists"})

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        UserProfile.objects.create(user=user)

        login(request, user)

        return redirect("animal_setup")

    return render(request, "register.html")

def login_user(request):
    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            user_obj = User.objects.get(username=username)
            profile = UserProfile.objects.get(user=user_obj)

            if profile.is_locked:
                return render(
                    request,
                    "login.html",
                    {"message": "Account Locked 🔒"}
                )

        except User.DoesNotExist:
            return render(
                request,
                "login.html",
                {"message": "Invalid username or password"}
            )

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            profile.failed_attempts = 0
            profile.save()

            login(request, user)

            return redirect("animal_verify")

        else:

            profile.failed_attempts += 1

            if profile.failed_attempts >= 3:
                profile.is_locked = True

            profile.save()

            return render(
                request,
                "login.html",
                {"message": "Invalid username or password"}
            )

    return render(request, "login.html")

def logout_user(request):
    logout(request)
    return redirect("login")