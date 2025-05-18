from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User,auth
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

# Create your views here.

def register_page(request):
    return render(request, 'accounts/register.html')

def login_page(request):
    return render(request,'accounts/login.html')

def logout_page(request):
    logout(request)
    return redirect("dashboard")
