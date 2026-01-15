from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['POST'])
def login_api(request):
    email = request.data.get('email', '')
    password = request.data.get('password', '')
    
    # Mock authentication for now
    if email and password:
        return Response({
            'success': True,
            'message': 'Login successful',
            'user': {
                'id': 1,
                'email': email,
                'name': 'Test User',
                'role': 'student'
            }
        })
    else:
        return Response({
            'success': False,
            'message': 'Email and password required'
        }, status=status.HTTP_400_BAD_REQUEST)