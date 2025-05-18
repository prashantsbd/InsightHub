from django.http import JsonResponse
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def register_api(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            print(data)
            fname = data.get("fname")
            lname = data.get("lname")
            email = data.get("email")
            password = data.get("password")
            username = data.get("username")

            if User.objects.filter(username=username).exists():
                return JsonResponse({"success": False, "error": "Username already taken."}, status=400)

            user = User.objects.create_user(username=username, password=password,
                                            first_name=fname, last_name=lname, email=email)
            login(request, user)
            return JsonResponse({"success": True, "message": "User registered successfully"})
        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)}, status=500)
    return JsonResponse({"error": "Only POST allowed"}, status=405)
