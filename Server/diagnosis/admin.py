from django.contrib import admin
from .models import Diagnosis


@admin.register(Diagnosis)
class DiagnosisAdmin(admin.ModelAdmin):
    """
    Admin interface for disease diagnosis records.
    Displays diagnosis history with filtering and search capabilities.
    """
    list_display = (
        'id', 'farm', 'disease_name', 'severity', 'confidence_score',
        'ai_model_used', 'created_at'
    )
    list_filter = ('severity', 'ai_model_used', 'created_at', 'farm')
    search_fields = ('disease_name', 'farm__farm_name', 'recommendation')
    readonly_fields = ('created_at', 'id', 'ai_model_used')

    fieldsets = (
        ('Diagnosis Information', {
            'fields': ('id', 'farm', 'disease_name', 'severity')
        }),
        ('AI Analysis', {
            'fields': ('ai_model_used', 'confidence_score', 'image')
        }),
        ('Recommendation', {
            'fields': ('recommendation',)
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        """
        Once a diagnosis is created, certain fields should not be editable.
        """
        if obj:
            return self.readonly_fields + ('farm', 'disease_name', 'confidence_score')
        return self.readonly_fields
