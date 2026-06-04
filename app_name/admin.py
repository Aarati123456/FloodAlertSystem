from django.contrib import admin

from .models import Alert, EmergencyContact, FloodArea, SafetyTip


@admin.register(FloodArea)
class FloodAreaAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'risk_level')
    search_fields = ('name', 'location')


@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ('title', 'severity', 'area', 'created_at')
    list_filter = ('severity', 'created_at')
    search_fields = ('title', 'message')


@admin.register(SafetyTip)
class SafetyTipAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title', 'content')


@admin.register(EmergencyContact)
class EmergencyContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'organization')
    search_fields = ('name', 'organization')
