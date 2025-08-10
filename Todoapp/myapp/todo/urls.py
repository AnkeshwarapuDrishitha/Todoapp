from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns = [
    path("index/",views.index,name='index'),
    path("login/",views.login_app,name='login'),
    path("register/",views.register,name='register'),
    path("home/",views.home,name='home'),
    path("add_todo/",views.add_bookstore,name='add_todo'),
    path("view_todo/",views.view_bookstore,name='view_todo')
]