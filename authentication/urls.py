from django.urls import path
from . import views

urlpatterns = [
    path("animal-setup/", views.animal_setup, name="animal_setup"),
    path("color-setup/", views.color_setup, name="color_setup"),
    path("animal-verify/", views.animal_verify, name="animal_verify"),
    path("color-verify/", views.color_verify, name="color_verify"),
    path("forgot-password/", views.forgot_password, name="forgot_password")
]