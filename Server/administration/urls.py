from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    AdminUserViewSet,
    AdminFarmViewSet,
    AdminDiagnosisViewSet,
    AdminAnalyticsView,
    AuditLogViewSet,
)

router = DefaultRouter()
router.register(r'users', AdminUserViewSet, basename='admin-users')
router.register(r'farms', AdminFarmViewSet, basename='admin-farms')
router.register(r'diagnoses', AdminDiagnosisViewSet, basename='admin-diagnoses')
router.register(r'audit', AuditLogViewSet, basename='admin-audit')

urlpatterns = [
    path('', include(router.urls)),
    path('analytics/', AdminAnalyticsView.as_view({'get': 'stats'}), name='admin-analytics'),
]
