from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, HttpResponseForbidden
from django.contrib.auth import authenticate
from insight_hub.models import Dashboard
from insight_hub.utils.for_qr import generate_dashboard_qr
from django.shortcuts import redirect
from django.urls import reverse
from django.contrib import messages

# Create your views here.
def index(request):
    if request.user.is_authenticated:
        dashboards=Dashboard.objects.filter(user=request.user)
        print(dashboards)
        return render(request,'insighthub/super_dashboard.html',{'all_dashboard':dashboards})
    else:
        return render(request,'insighthub/landing.html')
    
def dashboard(request, id):
    dashboard_obj = get_object_or_404(Dashboard, id=id)
    if dashboard_obj.is_public:
        return HttpResponse(f"Public Dashboard: {dashboard_obj.title}")
    elif request.user.is_authenticated:
        if request.user == dashboard_obj.user:
            return HttpResponse(f"Private Dashboard for {dashboard_obj.user.username}: {dashboard_obj.title}")
        elif request.user in dashboard_obj.allowed_users.all():
            return HttpResponse(f"Private Dashboard of {dashboard_obj.user.username}: {dashboard_obj.title}. You are viewing as an invitation.")
        else:
            return HttpResponseForbidden("You're not allowed to view this private dashboard.")
    else:
        request.session['dashboard_id'] = str(dashboard_obj.id)
        login_url = reverse('login') + '?dashboard='+str(dashboard_obj.id)+'&'+ 'next=' + reverse('dashboard', args=[dashboard_obj.id])
        messages.error(request, 'This dashboard is private. Please login to view.')
        return redirect(login_url)

def delete_dashboard(request,id):
    if request.user.is_authenticated:
        try:
            dashboard_obj=Dashboard.objects.filter(id=id).first()
            if dashboard_obj.user==request.user:
                if dashboard_obj:
                    messages.success(request, 'Dashboard Deleted!')
                    dashboard_obj.delete()
                    return redirect("index")
                else:
                    messages.error(request, 'Invalid dashboard ID')
                    return redirect("index")
            else:
                messages.error(request, 'Only owner can delete dashboard')
                return redirect(f"/dashboard/{id}")
        except:
            messages.error(request, 'Invalid dashboard ID')
            return redirect("index")
    else:
        messages.error(request, 'User not authenticated')
        return redirect("login")