from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FinancialScoreViewSet

router = DefaultRouter()
router.register(r'', FinancialScoreViewSet, basename='financial')

urlpatterns = [
    path('', include(router.urls)),
]
