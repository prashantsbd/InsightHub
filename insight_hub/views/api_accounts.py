from django.http import JsonResponse
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.views.decorators.csrf import csrf_exempt
import json
from django.views.decorators.http import require_POST

# @csrf_exempt
@require_POST
def register_api(request):
    try:
        data = json.loads(request.body)
        print(data)
        fname = data.get("fname")
        lname = data.get("lname")
        email = data.get("email")
        password = data.get("password")
        username = data.get("username")

        if User.objects.filter(username=username).exists():
            return JsonResponse({"success": False, "message": "Username already taken."}, status=400)

        user = User.objects.create_user(username=username, password=password,
                                        first_name=fname, last_name=lname, email=email)
        login(request, user)
        return JsonResponse({"success": True, "message": "User registered successfully"})
    except Exception as e:
        return JsonResponse({"success": False, "message": str(e)}, status=500)

@require_POST
def login_api(request):
    try:
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            return JsonResponse({"success": False,'message': 'Username and password required'}, status=400)

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return JsonResponse({"success": True,'message': 'Login successful', 'username': user.username})
        else:
            return JsonResponse({"success": False,'message': 'Invalid credentials'}, status=401)

    except json.JSONDecodeError:
        return JsonResponse({"success": False,'message': 'Invalid JSON'}, status=400)

@require_POST
def logout_api(request):
    logout(request)
    return JsonResponse({"success": True,'message': 'Logged out user'})
