from django.db import models
from farms.models import Farm


class Diagnosis(models.Model):
    SEVERITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]

    id = models.BigAutoField(primary_key=True)
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='diagnoses')
    image = models.ImageField(upload_to='diagnoses/%Y/%m/%d/')
    disease_name = models.CharField(max_length=100)
    confidence_score = models.FloatField(
        help_text="Confidence score from 0 to 1 (0-100%)"
    )
    severity = models.CharField(max_length=20, choices=SEVERITY_CHOICES)
    recommendation = models.TextField(blank=True, null=True)
    ai_model_used = models.CharField(max_length=100, default='ResNet50')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['farm', '-created_at']),
            models.Index(fields=['severity']),
            models.Index(fields=['-created_at']),
        ]

    def __str__(self):
        return f"{self.disease_name} on {self.farm.farm_name}"
