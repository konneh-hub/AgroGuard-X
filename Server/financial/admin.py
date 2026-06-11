from django.contrib import admin

from .models import FinancialScore


@admin.register(FinancialScore)
class FinancialScoreAdmin(admin.ModelAdmin):
    list_display = ('id', 'farm', 'score', 'eligibility', 'generated_at')
    search_fields = ('farm__farm_name', 'farm__owner__email')
    list_filter = ('eligibility',)
    readonly_fields = ('generated_at',)
