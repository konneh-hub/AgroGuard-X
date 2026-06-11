from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Farm
from .serializers import FarmSerializer, FarmCreateUpdateSerializer
from .services import FarmService
from .permissions import IsOwnerOrReadOnly


class FarmViewSet(viewsets.ModelViewSet):
    queryset = Farm.objects.all()
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status', 'district', 'crop_type']
    search_fields = ['farm_name', 'district', 'crop_type']
    ordering_fields = ['created_at', 'farm_name']
    ordering = ['-created_at']

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return FarmCreateUpdateSerializer
        return FarmSerializer

    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin':
            return Farm.objects.all()
        return Farm.objects.filter(owner=user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def my_farms(self, request):
        farms = FarmService.get_user_farms(request.user)
        serializer = FarmSerializer(farms, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def search(self, request):
        query = request.query_params.get('q', '')
        farms = FarmService.search_farms(request.user, query)
        serializer = FarmSerializer(farms, many=True)
        return Response(serializer.data)
