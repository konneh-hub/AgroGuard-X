from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from django.db.models import Count

from .permissions import IsAdminRole
from .serializers import (
    AdminUserSerializer,
    AdminFarmSerializer,
    AdminDiagnosisSerializer,
    AuditLogSerializer,
    AnalyticsSerializer,
)

from farms.models import Farm
from diagnosis.models import Diagnosis
from forecasting.models import YieldForecast
from financial.models import FinancialScore
from .models import AuditLog

User = get_user_model()


class AdminUserViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [permissions.IsAuthenticated, IsAdminRole]
    queryset = User.objects.all().order_by('-date_joined')
    serializer_class = AdminUserSerializer


class AdminFarmViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [permissions.IsAuthenticated, IsAdminRole]
    queryset = Farm.objects.select_related('owner').all()
    serializer_class = AdminFarmSerializer


class AdminDiagnosisViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [permissions.IsAuthenticated, IsAdminRole]
    queryset = Diagnosis.objects.select_related('farm').all()
    serializer_class = AdminDiagnosisSerializer


class AdminAnalyticsView(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticated, IsAdminRole]

    @action(detail=False, methods=['get'])
    def stats(self, request):
        users_count = User.objects.count()
        farms_count = Farm.objects.count()
        diagnoses_count = Diagnosis.objects.count()
        forecasts_count = YieldForecast.objects.count()
        financial_scores_count = FinancialScore.objects.count()

        payload = {
            'users_count': users_count,
            'farms_count': farms_count,
            'diagnoses_count': diagnoses_count,
            'forecasts_count': forecasts_count,
            'financial_scores_count': financial_scores_count,
        }
        serializer = AnalyticsSerializer(payload)
        return Response(serializer.data)


class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [permissions.IsAuthenticated, IsAdminRole]
    queryset = AuditLog.objects.select_related('user').all()
    serializer_class = AuditLogSerializer
