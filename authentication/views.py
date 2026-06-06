from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import AnimalSequence, ColorSequence
import json
from django.contrib.auth.models import User 

@login_required
def animal_setup(request):

    if request.method == "POST":

        data = json.loads(request.body)

        AnimalSequence.objects.update_or_create(
            user=request.user,
            defaults={
                "animal_1": data["animal_1"],
                "animal_2": data["animal_2"],
                "animal_3": data["animal_3"],
            }
        )

        return redirect("color_setup")

    return render(request, "animal_setup.html")

@login_required
def color_setup(request):

    if request.method == "POST":

        data = json.loads(request.body)

        ColorSequence.objects.update_or_create(
            user=request.user,
            defaults={
                "color_1": data["color_1"],
                "color_2": data["color_2"],
                "color_3": data["color_3"],
            }
        )

        return redirect("home")

    return render(request, "color_setup.html")

@login_required
def animal_verify(request):

    if request.method == "POST":

        data = json.loads(request.body)
        user_sequence = data["animals"]

        try:
            db = AnimalSequence.objects.get(user=request.user)

            correct = [db.animal_1, db.animal_2, db.animal_3]

            if user_sequence == correct:
                return JsonResponse({"status": "success"})
            else:
                return JsonResponse({"status": "fail"})

        except AnimalSequence.DoesNotExist:
            return JsonResponse({"status": "no_data"})

    return render(request, "animal_verify.html") 

@login_required
def color_verify(request):

    if request.method == "POST":

        data = json.loads(request.body)
        user_sequence = data["colors"]

        try:

            db = ColorSequence.objects.get(user=request.user)

            correct = [
                db.color_1,
                db.color_2,
                db.color_3
            ]

            if user_sequence == correct:
                return JsonResponse({"status": "success"})
            else:
                return JsonResponse({"status": "fail"})

        except ColorSequence.DoesNotExist:
            return JsonResponse({"status": "no_data"})

    return render(request, "color_verify.html")

def forgot_password(request):

    if request.method == "POST":

        username = request.POST.get("username")

        password1 = request.POST.get("password1")

        password2 = request.POST.get("password2")

        if password1 == password2:

            try:

                user = User.objects.get(username=username)

                user.set_password(password1)

                user.save()

                return render(
                request,
                    "forgot_password.html",
                    {
                        "success": "Password changed successfully! Please login."
                    }
                )

            except User.DoesNotExist:

                pass

    return render(request,"forgot_password.html")