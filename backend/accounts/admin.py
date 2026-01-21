from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    # Fields to display in list view
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'is_staff')
    
    # Filter options
    list_filter = ('role', 'is_staff', 'is_superuser')
    
    # Search fields
    search_fields = ('username', 'email', 'first_name', 'last_name', 'student_id')
    
    # Fieldsets for edit page
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email', 'phone', 'bio')}),
        ('University info', {'fields': ('student_id', 'department', 'year', 'role')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
         ('Important dates', {'fields': ('last_login', 'date_joined')}),  # Remove created_at
    )
    
    # Fieldsets for add page
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'role'),
        }),
    )
    
    # Ordering
    ordering = ('-date_joined',)

# Register your model
admin.site.register(CustomUser, CustomUserAdmin)