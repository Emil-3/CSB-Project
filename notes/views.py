from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

@login_required
def homeView(request):
    return render(request, "notes/index.html")

def registrationView(request):
    if request.method == "POST":
        User.objects.create_user(request.POST.get('username'), None, request.POST.get('password'))
        return redirect('/')
    return render(request, "notes/registration.html", {"form": AuthenticationForm})
