from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, HttpResponseForbidden
from django.contrib.auth import authenticate
from insight_hub.models import Dashboard
from insight_hub.utils.for_qr import generate_dashboard_qr

# Create your views here.
def index(request):
    if request.user.is_authenticated:
        return render(request,'insighthub/super_dashboard.html')
    else:
        return render(request,'insighthub/landing.html')
    
def dashboard(request, id):
    full_url=request.build_absolute_uri()
    ok= generate_dashboard_qr(full_url,id)
    print(ok)
    dashboard_obj = get_object_or_404(Dashboard, id=id)
    if dashboard_obj.is_public:
        # Anyone can view
        return HttpResponse(f"Public Dashboard: {dashboard_obj.title}")

    elif request.user.is_authenticated:
        # Only allow if the logged-in user is the owner (or allowed user)
        if request.user == dashboard_obj.user:
            return HttpResponse(f"Private Dashboard for {request.user.username}: {dashboard_obj.title}")
        else:
            return HttpResponseForbidden("❌ You're not allowed to view this private dashboard.")
    else:
        # Not logged in
        return HttpResponse("🔒 This dashboard is private. Please log in to view.")

