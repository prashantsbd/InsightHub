from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth import authenticate
from insight_hub.models import Dashboard

# Create your views here.
def index(request):
    if request.user.is_authenticated:
        print(request.user.username)
        return render(request,'insighthub/super_dashboard.html')
    else:
        return render(request,'insighthub/landing.html')
    
def dashboard(request, id):
    dashboard_obj = get_object_or_404(Dashboard, id=id)
    return HttpResponse(f"HELLO, Dashboard is {dashboard_obj.id} and {dashboard_obj.title}")
    return render(request, 'dashboard.html', {'dashboard': dashboard_obj})

