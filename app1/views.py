from django.shortcuts import render,redirect,get_object_or_404
from .forms import CustomUserForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required,user_passes_test
from django.views.decorators.csrf import csrf_protect
from .models import shortenedURL

def redirectToMyInfo(request):
    URL = "https://github.com/ChuyiCrack"
    return redirect(URL)

def not_authenticated(user):
    return not user.is_authenticated

@csrf_protect
def Logout(request):
    if request.method == "POST":
        logout(request)
        return redirect("login")

@user_passes_test(not_authenticated, login_url="mainView")
def Register(request):
    if request.method == "POST":
        form = CustomUserForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request , user)
            return redirect('mainView')
    else:
        form = CustomUserForm()
    
    context = {
        "form":form
    }
    return render(request,"app1/Register.html",context)

@user_passes_test(not_authenticated, login_url="mainView")
def Login(request):
    if request.method == "POST":
        form = AuthenticationForm(data = request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request,user)
            return redirect('mainView')
    else:
        form=AuthenticationForm()
    context = {"form":form}
    return render(request,"app1/index.html",context)

@login_required
def mainView(request):
    user = request.user
    currHost = request.get_host() + "/"
    errors = []
    urls = shortenedURL.objects.filter(Owner = user).all()
    if "shortLink" in request.POST:
        url = request.POST["url"]
        if not url:
            errors.append("URL cannot be empty")
        if shortenedURL.objects.filter(Owner = user , URL=url).exists():
            errors.append("You have already shortened this URL")
        elif not url.startswith("http"):
            errors.append("URL must start with http or https")
        else:
            shortenedURL.objects.create(Owner = user , URL = url)
            return redirect("mainView")
    elif "delete" in request.POST:
        IDToDelete = request.POST["delete"]
        shortenedURL.objects.get(ID=IDToDelete).delete()
        return redirect("mainView")
    context = {"user":user,"errors":errors,"urls":urls , "currHost":currHost}
    return render(request , "app1/mainView.html",context)

def redirection(request,id):
    instance = get_object_or_404(shortenedURL,ID=id)
    URL_Redirection = instance.URL
    return redirect(URL_Redirection)


