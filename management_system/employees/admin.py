from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    """Admin interface for Employee model."""
    
    list_display = ('name', 'role', 'customer_count', 'created_at')
    list_filter = ('role', 'created_at')
    search_fields = ('name', 'role')
    readonly_fields = ('created_at', 'updated_at', 'customer_count')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'role')
        }),
        ('Statistics', {
            'fields': ('customer_count',),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
