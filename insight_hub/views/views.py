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
        return render(request,'insighthub/super_dashboard.html',{'all_dashboard':dashboards})
    else:
        return render(request,'insighthub/landing.html')
    
def dashboard(request, id):
    dashboard_obj = get_object_or_404(Dashboard, id=id)
    if dashboard_obj.is_public:
        return render(request,'insighthub/dashboard.html',{"dashboard":dashboard_obj})
    elif request.user.is_authenticated:
        if request.user == dashboard_obj.user or request.user in dashboard_obj.allowed_users.all():
            return render(request,'insighthub/dashboard.html',{"dashboard":dashboard_obj})      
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

def update_dashboard(request,id):
    if request.user.is_authenticated:
        try:
            dashboard_obj=Dashboard.objects.filter(id=id)
            if dashboard_obj.exists():
                dashboard_obj=dashboard_obj.first()
                if dashboard_obj.user==request.user:
                    title=request.POST.get("title")
                    if title:
                        description=request.POST.get("description")
                        is_public=request.POST.get("is_public")
                        dashboard_obj.title=title
                        dashboard_obj.description=description
                        dashboard_obj.is_public=is_public
                        dashboard_obj.save()
                        messages.success(request, 'Dashboard Updated!')
                        return redirect(f"/dashboard/{id}")
                    else:
                        messages.error(request, "Title can't be empty")
                        return redirect(f"/dashboard/{id}")
                else:
                    messages.error(request, 'Only owner can update dashboard')
                    return redirect(f"/dashboard/{id}")
            else:
                messages.error(request, 'Invalid dashboard ID')
                return redirect("index")
        except Exception as e:
            print(e)
            messages.error(request, 'Invalid dashboard ID')
            return redirect("index")
    else:
        messages.error(request, 'User not authenticated')
        return redirect("login")