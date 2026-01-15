from django.contrib import admin
from django.urls import path
from django.http import JsonResponse
from accounts.views import login_api  # Import the login view


def hello_api(request):
    return JsonResponse({"message": "Hello from Django API! Connected successfully!"})

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/hello/', hello_api),
     path('api/auth/login/', login_api),  # Add login endpoint
]