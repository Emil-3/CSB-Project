from django.urls import path
from . import views

urlpatterns = [
    path("", views.homeView, name="home"),
    path("register/", views.registrationView, name="registration"),
    path("add/", views.addView, name="add"),
    path("delete/", views.deleteView, name="delete")
]
