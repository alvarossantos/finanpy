from django.contrib import admin
from django.contrib.auth import admin as auth_admin
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(auth_admin.UserAdmin):
    list_display = ('email', 'is_staff', 'is_active', 'date_joined')
    ordering = ('email',)
