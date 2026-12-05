from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Note

@login_required
def homeView(request):
    notes = Note.objects.filter(creator=request.user)
    return render(request, "notes/index.html", {"notes": notes})

def registrationView(request):
    if request.method == "POST":
        User.objects.create_user(request.POST.get('username'), None, request.POST.get('password'))
        return redirect('/')
    return render(request, "notes/registration.html", {"form": AuthenticationForm})

@login_required
def addView(request):
    if request.method == "POST":
        n = Note(content=request.POST.get("content"), creator=request.user)
        n.save()
    return redirect("/")

@login_required
def deleteView(request):
    if request.method == "POST":
        m = Note.objects.get(pk=request.POST.get('id'))
        m.delete()
    return redirect("/")
