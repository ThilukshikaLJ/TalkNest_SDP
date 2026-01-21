from rest_framework import serializers
from .models import CustomUser
from django.contrib.auth.password_validation import validate_password

# Base signup serializer
class UserSignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    confirm_password = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = CustomUser
        fields = [
            'email', 'username', 'password', 'confirm_password', 'role',
            'student_id', 'phone', 'department', 'year', 'bio'
        ]

    def validate(self, attrs):
        if attrs['password'] != attrs['confirm_password']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        
        # Student-specific validation
        if attrs.get('role') == 'student' and not attrs.get('student_id'):
            raise serializers.ValidationError({"student_id": "Student ID is required for students."})
        
        return attrs

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        user = CustomUser.objects.create(
            email=validated_data['email'],
            username=validated_data['username'],
            role=validated_data['role'],
            student_id=validated_data.get('student_id', ''),
            phone=validated_data.get('phone', ''),
            department=validated_data.get('department', ''),
            year=validated_data.get('year'),
            bio=validated_data.get('bio', ''),
        )
        user.set_password(validated_data['password'])
        user.save()
        return user

# Login serializer
class UserLoginSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(required=True, write_only=True)
