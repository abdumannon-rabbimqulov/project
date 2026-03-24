from django.contrib import admin
from .models import Order, OrderUpdate

class OrderUpdateInline(admin.TabularInline):
    model = OrderUpdate
    extra = 1
    readonly_fields = ('created_at',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'service', 'client', 'freelancer', 'price', 'status', 'created_at')
    list_filter = ('status', 'created_at', 'completed_at')
    search_fields = ('title', 'client__username', 'freelancer__username', 'service__title')
    readonly_fields = ('created_at', 'accepted_at', 'completed_at')
    inlines = [OrderUpdateInline]
    fieldsets = (
        ('Order Details', {'fields': ('service', 'client', 'freelancer', 'title', 'description')}),
        ('Pricing', {'fields': ('price',)}),
        ('Status', {'fields': ('status',)}),
        ('Dates', {'fields': ('created_at', 'accepted_at', 'completed_at', 'due_date')}),
        ('Requirements', {'fields': ('requirements', 'attachments')}),
    )

@admin.register(OrderUpdate)
class OrderUpdateAdmin(admin.ModelAdmin):
    list_display = ('order', 'updated_by', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('order__id', 'updated_by__username', 'message')
    readonly_fields = ('created_at',)
