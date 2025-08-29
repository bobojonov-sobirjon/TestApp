from django.contrib import admin
from .models import Order, Service

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_active', 'created_at')
    list_filter = ('category', 'is_active', 'created_at')
    search_fields = ('name', 'description', 'category')
    ordering = ('name',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'client', 'worker', 'service', 'status', 'total_price', 'created_at')
    list_filter = ('status', 'created_at', 'service__category')
    search_fields = ('client__username', 'worker__username', 'service__name')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Order Information', {
            'fields': ('client', 'worker', 'service', 'status', 'total_price')
        }),
        ('Order Details', {
            'fields': ('description', 'address', 'phone')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'completed_at'),
            'classes': ('collapse',)
        }),
    )
