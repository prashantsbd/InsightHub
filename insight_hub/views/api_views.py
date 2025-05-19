from django.http import JsonResponse
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.views.decorators.csrf import csrf_exempt
import json
from django.views.decorators.http import require_POST

@require_POST
def upload_csv(request):
    data = json.loads(request.body)
    print(data)
    if data.user.is_authenticated:
        user=request.user
        # file=request.
        return  JsonResponse({"user":True})
    else:
        return  JsonResponse({"user":False})