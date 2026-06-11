from django.db import models
from farms.models import Farm


class FinancialScore(models.Model):
    id = models.BigAutoField(primary_key=True)
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='financial_scores')
    score = models.FloatField(help_text='Calculated financial risk score')
    eligibility = models.BooleanField(help_text='Whether the farm is eligible for financial assistance')
    generated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-generated_at']
        indexes = [
            models.Index(fields=['farm', '-generated_at']),
            models.Index(fields=['generated_at']),
        ]
        verbose_name = 'Financial Score'
        verbose_name_plural = 'Financial Scores'

    def __str__(self):
        return f'Financial score for {self.farm.farm_name} ({self.score})'
