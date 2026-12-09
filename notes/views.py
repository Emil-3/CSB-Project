import logging
from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
# FLAW 4 also includes the next line being omitted:
#from django.contrib.auth.password_validation import validate_password
from .models import Note

logger = logging.getLogger(__name__)

@login_required
def homeView(request):
    notes = Note.objects.filter(creator=request.user)
    return render(request, "notes/index.html", {"notes": notes})

@login_required
def searchView(request):
    search = request.GET.get('search')
# FLAW 3 exists in the next two lines of code:
    sql = f"SELECT id, content FROM notes_note WHERE creator_id = '{request.user.id}' AND content LIKE '%{search}%'"
    notes = Note.objects.raw(sql)
# Fix for FLAW 3 immediately above is to replace the two above lines of code with the next line of code uncommented:
#    notes = Note.objects.filter(creator=request.user, content__contains=search)
    return render(request, "notes/search.html", {"notes": notes, "search": search})


def registrationView(request):
    if request.method == "POST":
# The next four lines have been omitted in FLAW 4. Check the imports for an additional omitted line.
#        try:
#            validate_password(request.POST.get('password'))
#        except Exception as e:
#            return render(request, "notes/registration.html", {"form": AuthenticationForm, "errors": e})
        username = request.POST.get('username')
        found_user = User.objects.filter(username=username)
        if found_user:
            message = f"Username '{username}' is already in use. Choose another username."
            return render(request, "notes/registration.html", {"form": AuthenticationForm, "errors": [message]})
        User.objects.create_user(username, None, request.POST.get('password'))
        return redirect('/')
    return render(request, "notes/registration.html", {"form": AuthenticationForm})

def loginView(request):
    if request.method == "POST":
        password = request.POST.get("password")
        username = request.POST.get("username")
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            # a part of FLAW 5 is in the next line of code:
            logger.warning("Login succeeded with username: %s and password: %s", username, password)
            # First partial fix for FLAW 5: replace the line of code immediately above with the next line uncommented:
            #logger.warning("Login succeeded with username: %s", username)
        else:
            # a part of FLAW 5 is in the next line of code:
            logger.warning("Login failed with username: %s and password: %s", username, password)
            # Second partial fix for FLAW 5: replace the line of code immediately above
            # with the following four lines of code uncommented:
            #found_user = User.objects.filter(username=username)
            #if not found_user:
            #    username = "unknown_user"
            #logger.warning("Login failed with username: %s", username)
    if request.user.is_authenticated:
        return redirect('/')
    return render(request, "notes/login.html", {"form": AuthenticationForm})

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
        # FLAW 1: the next two commented lines of code are omitted:
        # if m.creator != request.user:
        #    return redirect("/")
        m.delete()
    return redirect("/")
