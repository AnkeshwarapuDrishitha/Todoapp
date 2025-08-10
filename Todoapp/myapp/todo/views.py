from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import login,authenticate 
from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
# Create your views here.
def index(request):
    return render(request,"index.html")
def login_app(request):
    if request.method=="POST":
        email=request.POST.get("emailid")
        password=request.POST.get("password") 
        user=authenticate(request,username=email,password=password)
        if user is not None:
            login(request,user)
            return redirect('home')
        else:
           return render(request,"login.html",{'error':"invalid credentials"})
    return render(request,"login.html")
@login_required
def add_bookstore(request):
    return render(request,"add_bookstore.html")
@login_required
def view_bookstore(request):
    return render(request,"view_bookstore.html")
def home(request):
    return render(request,"home.html")
def register(request):
    if request.method=="POST":
        name=request.POST.get("name") 
        email=request.POST.get("emailid")
        password=request.POST.get("password")
        cpassword=request.POST.get("cpassword")
        if password!=cpassword:
            return render(request,"register.html",{'error':"password mismatch"})
        if User.objects.filter(username=email).exists():
            return render(request,"register.html",{'error':'email already exixts'})
        user=User.objects.create_user(
            username=name,
            email=email,
            password=password,
            first_name=name
        )
        login(request,user)
        return redirect('login')
    return render(request,"register.html")
