from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Profile Information', {'fields': ('avatar', 'bio', 'phone', 'country', 'city')}),
        ('Freelancer Information', {'fields': ('role', 'hourly_rate', 'skills')}),
        ('Rating', {'fields': ('average_rating', 'total_reviews')}),
        ('Account Status', {'fields': ('is_verified', 'created_at', 'updated_at')}),
    )
    readonly_fields = ('created_at', 'updated_at')
    list_display = ('username', 'email', 'role', 'average_rating', 'is_verified')
    list_filter = ('role', 'is_verified', 'created_at')
    search_fields = ('username', 'email', 'first_name', 'last_name')
