from django.http import JsonResponse
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
import json
from django.views.decorators.http import require_POST
from insight_hub.models import Dashboard
from django.contrib import messages
from insight_hub.utils.for_qr import generate_dashboard_qr

@require_POST
def upload_csv(request):
    if request.user.is_authenticated:
        files=request.FILES.get("main_file")
        return  JsonResponse({"user":True})
    else:
        return  JsonResponse({"user":False})

@require_POST
def create_dashboard(request):
    if request.user.is_authenticated:
        user=request.user
        data = json.loads(request.body)
        title=data.get("title")
        if title:
            description=data.get("description")
            is_public=data.get("is_public")
            dashboard_obj=Dashboard.objects.create(user=user,title=title,description=description,is_public=is_public)
            generate_dashboard_qr(full_url=request.build_absolute_uri(), dash_id=dashboard_obj.id)
            messages.success(request, 'Dashboard created successfully!')
            return JsonResponse({"success":True,"message":"Dashboard created successfully","redirect_url" : f"/dashboard/{dashboard_obj.id}" })
        else:
            return JsonResponse({"success":False,"error":"Title can't be empty!"})
    else:
        return JsonResponse({"success":False,"error":"User not authenticated!"})
