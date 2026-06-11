from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from .models import WeatherRecord
from .serializers import WeatherRecordSerializer, WeatherRecordCreateSerializer, WeatherRecordListSerializer
from .services import WeatherService
from .permissions import IsFarmOwnerOrReadOnly


class WeatherRecordViewSet(viewsets.ModelViewSet):
    """ViewSet for weather records with filtering, searching, and custom actions."""
    
    permission_classes = [IsAuthenticated, IsFarmOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['farm', 'weather_condition']
    search_fields = ['farm__farm_name', 'weather_condition']
    ordering_fields = ['forecast_date', 'temperature', 'created_at']
    ordering = ['-forecast_date']
    
    def get_queryset(self):
        """Get weather records - admin sees all, regular users see only their farm records."""
        user = self.request.user
        if user.is_staff:
            return WeatherRecord.objects.select_related('farm').order_by('-forecast_date')
        return WeatherService.get_user_weather_records(user)
    
    def get_serializer_class(self):
        """Route to appropriate serializer based on action."""
        if self.action == 'create' or self.action == 'update' or self.action == 'partial_update':
            return WeatherRecordCreateSerializer
        elif self.action == 'list':
            return WeatherRecordListSerializer
        return WeatherRecordSerializer
    
    def perform_create(self, serializer):
        """Create weather record - validate farm ownership."""
        farm = serializer.validated_data.get('farm')
        if farm.owner != self.request.user:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied('You do not have permission to add weather records to this farm.')
        serializer.save()
    
    @action(detail=False, methods=['get'])
    def current(self, request):
        """Get current weather for user's farms."""
        farm_id = request.query_params.get('farm_id')
        
        if not farm_id:
            return Response(
                {'error': 'farm_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            from farms.models import Farm
            farm = Farm.objects.get(id=farm_id, owner=request.user)
        except Farm.DoesNotExist:
            return Response(
                {'error': 'Farm not found or you do not have permission to access it'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        current_weather = WeatherService.get_current_weather(farm)
        if not current_weather:
            return Response(
                {'message': 'No weather records available for this farm'},
                status=status.HTTP_200_OK
            )
        
        serializer = WeatherRecordSerializer(current_weather)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def forecast(self, request):
        """Get weather forecast for user's farm."""
        farm_id = request.query_params.get('farm_id')
        days = request.query_params.get('days', 7)
        
        try:
            days = int(days)
            if days < 1 or days > 30:
                days = 7
        except ValueError:
            days = 7
        
        if not farm_id:
            return Response(
                {'error': 'farm_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            from farms.models import Farm
            farm = Farm.objects.get(id=farm_id, owner=request.user)
        except Farm.DoesNotExist:
            return Response(
                {'error': 'Farm not found or you do not have permission to access it'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        forecast_data = WeatherService.get_weather_forecast(farm, days=days)
        serializer = self.get_serializer(forecast_data, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def history(self, request):
        """Get weather history for user's farm."""
        farm_id = request.query_params.get('farm_id')
        days = request.query_params.get('days', 30)
        
        try:
            days = int(days)
            if days < 1 or days > 365:
                days = 30
        except ValueError:
            days = 30
        
        if not farm_id:
            return Response(
                {'error': 'farm_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            from farms.models import Farm
            farm = Farm.objects.get(id=farm_id, owner=request.user)
        except Farm.DoesNotExist:
            return Response(
                {'error': 'Farm not found or you do not have permission to access it'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        history_data = WeatherService.get_weather_history(farm, days=days)
        serializer = self.get_serializer(history_data, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def recommendations(self, request):
        """Get weather-based farming recommendations."""
        farm_id = request.query_params.get('farm_id')
        
        if not farm_id:
            return Response(
                {'error': 'farm_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            from farms.models import Farm
            farm = Farm.objects.get(id=farm_id, owner=request.user)
        except Farm.DoesNotExist:
            return Response(
                {'error': 'Farm not found or you do not have permission to access it'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        current_weather = WeatherService.get_current_weather(farm)
        if not current_weather:
            return Response(
                {'error': 'No weather data available for recommendations'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        recommendations = WeatherService.generate_weather_recommendation(current_weather)
        return Response({
            'farm_id': farm.id,
            'farm_name': farm.farm_name,
            'weather_condition': current_weather.weather_condition,
            'recommendations': recommendations
        })
    
    @action(detail=False, methods=['get'])
    def alerts(self, request):
        """Get weather alerts for user's farm."""
        farm_id = request.query_params.get('farm_id')
        
        if not farm_id:
            return Response(
                {'error': 'farm_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            from farms.models import Farm
            farm = Farm.objects.get(id=farm_id, owner=request.user)
        except Farm.DoesNotExist:
            return Response(
                {'error': 'Farm not found or you do not have permission to access it'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        alerts = WeatherService.get_weather_alerts(farm)
        return Response({
            'farm_id': farm.id,
            'farm_name': farm.farm_name,
            'alerts': alerts
        })
