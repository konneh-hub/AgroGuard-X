from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import YieldForecastViewSet

router = DefaultRouter()
router.register(r'', YieldForecastViewSet, basename='yieldforecast')

urlpatterns = [
    path('', include(router.urls)),
]
