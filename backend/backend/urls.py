from django.contrib import admin
from django.urls import path
from django.http import JsonResponse
from accounts.views import SignupView, LoginView, VerifyEmailView, ApproveInstructorView

# Simple test endpoint
def hello_api(request):
    return JsonResponse({"message": "Hello from Django API! Connected successfully!"})

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/hello/', hello_api),

    # Authentication endpoints
    path('api/auth/signup/', SignupView.as_view(), name='signup'),
    path('api/auth/login/', LoginView.as_view(), name='login'),
    path('api/auth/verify-email/<str:token>/', VerifyEmailView.as_view(), name='verify-email'),
    path('api/auth/approve-instructor/<str:token>/', ApproveInstructorView.as_view(), name='approve-instructor'),
]
