from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Farm(models.Model):
    ACTIVE = 'active'
    INACTIVE = 'inactive'
    FALLOW = 'fallow'

    STATUS_CHOICES = [
        (ACTIVE, 'Active'),
        (INACTIVE, 'Inactive'),
        (FALLOW, 'Fallow'),
    ]

    id = models.BigAutoField(primary_key=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='farms')
    farm_name = models.CharField(max_length=256)
    crop_type = models.CharField(max_length=128)
    farm_size = models.FloatField(help_text='Size in hectares')
    district = models.CharField(max_length=128)
    chiefdom = models.CharField(max_length=128, blank=True, null=True)
    latitude = models.FloatField()
    longitude = models.FloatField()
    planting_date = models.DateField()
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default=ACTIVE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['owner', 'created_at']),
            models.Index(fields=['district']),
            models.Index(fields=['status']),
        ]

    def __str__(self):
        return f"{self.farm_name} ({self.owner.email})"
