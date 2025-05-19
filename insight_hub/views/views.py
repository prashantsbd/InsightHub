from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth import authenticate

# Create your views here.
def dashboard(request):
    if request.user.is_authenticated:
        print(request.user.username)
        return render(request,'insighthub/super_dashboard.html')
    else:
        return render(request,'insighthub/landing.html')
