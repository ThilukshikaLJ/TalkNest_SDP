from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from django.contrib.auth import get_user_model, authenticate
import jwt, secrets, datetime

from .utils import send_verification_email, send_hod_approval_email

User = get_user_model()
SECRET_KEY = 'talknest-secret-key-2026'  # Change this for production

# ==========================
# Signup API
# ==========================
class SignupView(APIView):
    """
    Handles registration for both students and instructors
    """
    def post(self, request):
        data = request.data
        
        required_fields = ['email', 'password', 'first_name', 'last_name', 'role']
        for field in required_fields:
            if not data.get(field):
                return Response({'success': False, 'error': f'{field} is required'}, status=status.HTTP_400_BAD_REQUEST)
        
        if User.objects.filter(email=data['email']).exists():
            return Response({'success': False, 'error': 'Email already registered'}, status=status.HTTP_400_BAD_REQUEST)
        
        role = data['role'].lower()
        errors = []
        if role not in ['student', 'instructor']:
            errors.append('Invalid role')

        if role == 'student':
            if not data.get('student_id'):
                errors.append('Student ID is required for students')
            if not data.get('year'):
                errors.append('Academic year is required for students')
        
        if errors:
            return Response({'success': False, 'errors': errors}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            # Create user
            user = User.objects.create_user(
                username=data['email'],
                email=data['email'],
                password=data['password'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                role=role,
                student_id=data.get('student_id'),
                year=data.get('year'),
                phone=data.get('phone', ''),
                department=data.get('department', '')
            )
            
            # Generate verification token
            token = secrets.token_urlsafe(32)
            user.verification_token = token
            user.token_expiry = timezone.now() + timezone.timedelta(hours=24)
            user.is_active = False  # Inactive until verification
            user.save()
            
            # Send verification
            if role == 'student':
                send_verification_email(user.email, token, user.first_name, role)
                message = "Registration successful! Check your email for verification link."
            else:  # instructor
                send_hod_approval_email(user, token)
                message = "Registration submitted! HOD approval required."
            
            return Response({
                'success': True,
                'message': message,
                'user': {
                    'id': user.id,
                    'email': user.email,
                    'role': user.role
                }
            }, status=status.HTTP_201_CREATED)
        
        except Exception as e:
            return Response({'success': False, 'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# ==========================
# Login API
# ==========================
class LoginView(APIView):
    """
    Email + password login, returns JWT
    """
    def post(self, request):
        email = request.data.get('email', '').lower()
        password = request.data.get('password', '')

        # Authenticate user
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({'success': False, 'message': 'Invalid email or password'}, status=status.HTTP_401_UNAUTHORIZED)
        
        if user.check_password(password):
            payload = {
                'user_id': user.id,
                'email': user.email,
                'username': user.username,
                'name': f"{user.first_name} {user.last_name}".strip() or user.username,
                'role': user.role,
                'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24),
                'iat': datetime.datetime.utcnow()
            }
            token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')
            return Response({
                'success': True,
                'message': 'Login successful',
                'token': token,
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'name': f"{user.first_name} {user.last_name}".strip() or user.username,
                    'role': user.role,
                    'student_id': user.student_id,
                    'department': user.department,
                    'year': user.year
                }
            })
        else:
            return Response({'success': False, 'message': 'Invalid email or password'}, status=status.HTTP_401_UNAUTHORIZED)


# ==========================
# Verify Email
# ==========================
class VerifyEmailView(APIView):
    """
    Student clicks email verification link
    """
    def get(self, request, token):
        try:
            user = User.objects.get(verification_token=token)
            if user.token_expiry and user.token_expiry < timezone.now():
                return Response({'success': False, 'error': 'Verification link has expired'}, status=status.HTTP_400_BAD_REQUEST)
            
            user.verification_status = 'verified'
            user.is_active = True
            user.verification_token = None
            user.token_expiry = None
            user.verified_at = timezone.now()
            user.save()
            
            return Response({
                'success': True,
                'message': 'Email verified successfully! You can now login.',
                'user': {
                    'email': user.email,
                    'name': f"{user.first_name} {user.last_name}",
                    'role': user.role
                }
            })
        
        except User.DoesNotExist:
            return Response({'success': False, 'error': 'Invalid verification token'}, status=status.HTTP_400_BAD_REQUEST)


# ==========================
# HOD Approve Instructor
# ==========================
class ApproveInstructorView(APIView):
    """
    HOD approves/rejects instructor via link
    """
    def get(self, request, token):
        action = request.GET.get('action', '').lower()
        try:
            user = User.objects.get(verification_token=token, role='instructor')
            
            if action == 'approve':
                user.verification_status = 'verified'
                user.is_active = True
                user.verification_token = None
                user.token_expiry = None
                user.verified_at = timezone.now()
                user.save()
                print(f"✅ Instructor {user.email} approved by HOD")
                return Response({'success': True, 'message': f'Instructor {user.email} has been approved!'})

            elif action == 'reject':
                user.verification_status = 'rejected'
                user.save()
                print(f"❌ Instructor {user.email} rejected by HOD")
                return Response({'success': True, 'message': f'Instructor {user.email} has been rejected.'})
            
            else:
                return Response({'success': False, 'error': 'Invalid action. Use ?action=approve or ?action=reject'}, status=status.HTTP_400_BAD_REQUEST)
        
        except User.DoesNotExist:
            return Response({'success': False, 'error': 'Invalid or expired token'}, status=status.HTTP_400_BAD_REQUEST)
