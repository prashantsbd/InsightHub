from django.http import JsonResponse
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
import json
from django.views.decorators.http import require_POST
from insight_hub.models import Dashboard

@require_POST
def upload_csv(request):
    if request.user.is_authenticated:
        files=request.FILES.get("main_file")
        return  JsonResponse({"user":True})
    else:
        return  JsonResponse({"user":False})
    return None

@require_POST
def create_dashboard(request):
    if request.user.is_authenticated:
        user=request.user
        data = json.loads(request.body)
        title=data.get("title")
        description=data.get("description")
        is_public=data.get("is_public")
        dashboard=Dashboard.objects.create(user=user,title=title,description=description,is_public=is_public)
        return JsonResponse({"success":True,"message":"Dashboard Created Successfully","dashboard_title":dashboard.title})
    else:
        return JsonResponse({"success":False,"message":"User not authenticated!"})
