from django.contrib import admin
from .models import Review

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'service', 'reviewer', 'freelancer', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('service__title', 'reviewer__username', 'freelancer__username', 'comment')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Review Details', {'fields': ('order', 'reviewer', 'service', 'freelancer')}),
        ('Rating', {'fields': ('rating', 'comment')}),
        ('Aspect Ratings', {'fields': ('communication_rating', 'quality_rating', 'timeliness_rating')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )
