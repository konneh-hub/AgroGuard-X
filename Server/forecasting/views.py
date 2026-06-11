from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.exceptions import MethodNotAllowed
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import YieldForecast
from .serializers import (
    YieldForecastSerializer,
    YieldForecastListSerializer,
    YieldForecastCreateSerializer,
)
from .services import ForecastingService
from .permissions import IsForecastOwnerOrReadOnly


class YieldForecastViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = YieldForecast.objects.all()
    permission_classes = [permissions.IsAuthenticated, IsForecastOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['farm', 'forecast_date', 'model_used']
    search_fields = ['farm__farm_name', 'farm__owner__email', 'model_used']
    ordering_fields = ['forecast_date', 'created_at', 'predicted_yield']
    ordering = ['-forecast_date', '-created_at']

    def get_queryset(self):
        user = self.request.user
        if user.is_staff or getattr(user, 'role', None) == 'admin':
            return YieldForecast.objects.select_related('farm').all()
        return ForecastingService.get_user_forecasts(user)

    def get_serializer_class(self):
        if self.action == 'list':
            return YieldForecastListSerializer
        return YieldForecastSerializer

    @action(detail=False, methods=['post'], url_path='generate')
    def generate(self, request):
        serializer = YieldForecastCreateSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)

        farm = serializer.validated_data['farm']
        forecast_date = serializer.validated_data.get('forecast_date')

        forecast = ForecastingService.generate_yield_forecast(farm, forecast_date)
        output = YieldForecastSerializer(forecast)
        return Response(output.data, status=status.HTTP_201_CREATED)

    def create(self, request, *args, **kwargs):
        raise MethodNotAllowed('POST')
