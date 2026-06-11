from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.exceptions import MethodNotAllowed

from .serializers import (
    FinancialScoreSerializer,
    FinancialScoreCreateSerializer,
)
from .services import FinancialService


class FinancialScoreViewSet(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=False, methods=['post'], url_path='score')
    def score(self, request):
        serializer = FinancialScoreCreateSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)

        farm = serializer.validated_data['farm']
        forecast = FinancialService.generate_financial_score(farm)

        return Response(FinancialScoreSerializer(forecast).data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['get'], url_path='history')
    def history(self, request):
        user = request.user
        scores = FinancialService.get_user_financial_scores(user)
        serializer = FinancialScoreSerializer(scores, many=True)
        return Response(serializer.data)

    def create(self, request, *args, **kwargs):
        raise MethodNotAllowed('POST')
