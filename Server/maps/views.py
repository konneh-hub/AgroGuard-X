from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response

from .services import MapsService


class MapViewSet(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=False, methods=['get'], url_path='disease-distribution')
    def disease_distribution(self, request):
        data = MapsService.get_disease_distribution(request.user)
        return Response({'distribution': data})

    @action(detail=False, methods=['get'], url_path='outbreaks')
    def outbreaks(self, request):
        data = MapsService.get_outbreaks(request.user)
        return Response({'outbreaks': data})
