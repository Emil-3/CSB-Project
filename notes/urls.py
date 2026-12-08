from django.urls import path
from . import views

urlpatterns = [
    path("", views.homeView, name="home"),
    path("search/", views.searchView, name="search"),
    path("register/", views.registrationView, name="registration"),
    path("login/", views.loginView, name="login"),
    path("add/", views.addView, name="add"),
    path("delete/", views.deleteView, name="delete")
]
