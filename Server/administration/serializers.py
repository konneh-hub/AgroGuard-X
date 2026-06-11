from rest_framework import serializers
from django.contrib.auth import get_user_model

from farms.models import Farm
from diagnosis.models import Diagnosis
from forecasting.models import YieldForecast

from .models import AuditLog

User = get_user_model()


class AdminUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'full_name', 'email', 'role', 'is_staff', 'is_active', 'date_joined')
        read_only_fields = fields


class AdminFarmSerializer(serializers.ModelSerializer):
    owner_email = serializers.CharField(source='owner.email', read_only=True)

    class Meta:
        model = Farm
        fields = ('id', 'farm_name', 'owner', 'owner_email', 'district', 'crop_type', 'status', 'created_at')
        read_only_fields = fields


class AdminDiagnosisSerializer(serializers.ModelSerializer):
    farm_name = serializers.CharField(source='farm.farm_name', read_only=True)

    class Meta:
        model = Diagnosis
        fields = ('id', 'farm', 'farm_name', 'disease_name', 'confidence_score', 'severity', 'created_at')
        read_only_fields = fields


class AuditLogSerializer(serializers.ModelSerializer):
    user_email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = AuditLog
        fields = ('id', 'user', 'user_email', 'action', 'model_name', 'object_id', 'changes', 'ip_address', 'created_at')
        read_only_fields = fields


class AnalyticsSerializer(serializers.Serializer):
    users_count = serializers.IntegerField()
    farms_count = serializers.IntegerField()
    diagnoses_count = serializers.IntegerField()
    forecasts_count = serializers.IntegerField()
    financial_scores_count = serializers.IntegerField()
