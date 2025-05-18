from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth import authenticate

# Create your views here.
def dashboard(request):
    if request.user.is_authenticated:
        print(request.user.username)
        return HttpResponse(f"WELCOME TO DASHBOARD \t USER: {request.user.username}")
    else:
        return HttpResponse(f"WELCOME TO DASHBOARD BUT YOU ARE NOT AUTHENTICATED!")
