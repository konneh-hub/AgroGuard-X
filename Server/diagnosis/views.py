from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from farms.models import Farm
from .models import Diagnosis
from .serializers import (
    DiagnosisSerializer,
    DiagnosisCreateSerializer,
    DiagnosisListSerializer,
)
from .services import DiagnosisService
from .permissions import IsFarmOwnerOrReadOnly, IsAuthenticatedAndFarmOwner


class DiagnosisViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing farm disease diagnoses.
    
    Features:
    - CRUD operations for diagnoses
    - Filter by severity and farm
    - Search by disease name
    - Custom actions for upload, analyze, history retrieval
    - Ownership-based access control
    
    Endpoints:
    - GET /api/diagnosis/ - List all diagnoses (user's farms only)
    - POST /api/diagnosis/ - Create new diagnosis
    - GET /api/diagnosis/{id}/ - Retrieve specific diagnosis
    - PUT /api/diagnosis/{id}/ - Update diagnosis
    - PATCH /api/diagnosis/{id}/ - Partial update diagnosis
    - DELETE /api/diagnosis/{id}/ - Delete diagnosis
    - GET /api/diagnosis/my_farm_diagnoses/ - Get diagnoses for specific farm
    - GET /api/diagnosis/critical_only/ - Get only critical severity diagnoses
    - GET /api/diagnosis/search?q=query - Search diagnoses
    """

    permission_classes = [IsAuthenticated, IsFarmOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['severity', 'farm', 'ai_model_used']
    search_fields = ['disease_name', 'farm__farm_name']
    ordering_fields = ['created_at', 'confidence_score', 'severity']
    ordering = ['-created_at']

    def get_queryset(self):
        """
        Filter diagnoses based on user ownership.
        - Admin users see all diagnoses
        - Regular users see only diagnoses from their own farms
        """
        user = self.request.user
        if user.is_staff or user.role == 'admin':
            return Diagnosis.objects.all()
        return DiagnosisService.get_user_diagnoses(user)

    def get_serializer_class(self):
        """
        Use different serializers for different actions:
        - List action uses lightweight DiagnosisListSerializer
        - Create/Update actions use DiagnosisCreateSerializer
        - Retrieve/default uses full DiagnosisSerializer
        """
        if self.action == 'list':
            return DiagnosisListSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return DiagnosisCreateSerializer
        return DiagnosisSerializer

    def perform_create(self, serializer):
        """
        Override to ensure diagnosis is associated with user's farm.
        """
        farm = serializer.validated_data.get('farm')
        if farm.owner != self.request.user:
            raise PermissionDenied('You can only create diagnoses for your own farms')
        serializer.save()

    @action(detail=False, methods=['get'], url_path='my_farm_diagnoses')
    def my_farm_diagnoses(self, request):
        """
        Get all diagnoses for user's farms.
        
        Query Parameters:
        - farm_id: Filter by specific farm
        - severity: Filter by severity level
        
        Returns list of user's diagnoses with pagination.
        """
        diagnoses = DiagnosisService.get_user_diagnoses(request.user)
        
        # Optional filtering by farm_id
        farm_id = request.query_params.get('farm_id')
        if farm_id:
            try:
                farm = Farm.objects.get(id=farm_id, owner=request.user)
                diagnoses = DiagnosisService.get_farm_diagnoses(farm)
            except Farm.DoesNotExist:
                return Response(
                    {'error': 'Farm not found or you do not have access'},
                    status=status.HTTP_404_NOT_FOUND
                )
        
        # Optional filtering by severity
        severity = request.query_params.get('severity')
        if severity:
            diagnoses = diagnoses.filter(severity=severity)
        
        page = self.paginate_queryset(diagnoses)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(diagnoses, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='critical_only')
    def critical_only(self, request):
        """
        Get only critical severity diagnoses for user's farms.
        Used for alerting to urgent issues.
        
        Returns list of critical diagnoses ordered by most recent first.
        """
        critical_diagnoses = DiagnosisService.get_critical_diagnoses(request.user)
        
        page = self.paginate_queryset(critical_diagnoses)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(critical_diagnoses, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='search')
    def search_diagnoses(self, request):
        """
        Search diagnoses by disease name or farm name.
        
        Query Parameters:
        - q: Search query string (required)
        
        Returns matching diagnoses ordered by most recent first.
        """
        query = request.query_params.get('q', '')
        if not query:
            return Response(
                {'error': 'Search query parameter "q" is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        diagnoses = DiagnosisService.search_diagnoses(request.user, query)
        
        page = self.paginate_queryset(diagnoses)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(diagnoses, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'], url_path='details')
    def get_details(self, request, pk=None):
        """
        Get detailed information about a specific diagnosis.
        Includes full recommendation and AI model details.
        """
        diagnosis = self.get_object()
        serializer = self.get_serializer(diagnosis)
        return Response(serializer.data)
