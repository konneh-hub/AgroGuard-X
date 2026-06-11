from rest_framework import serializers

from farms.models import Farm
from .models import FinancialScore


class FinancialScoreSerializer(serializers.ModelSerializer):
    farm_name = serializers.CharField(source='farm.farm_name', read_only=True)

    class Meta:
        model = FinancialScore
        fields = [
            'id',
            'farm',
            'farm_name',
            'score',
            'eligibility',
            'generated_at',
        ]
        read_only_fields = ['id', 'farm_name', 'score', 'eligibility', 'generated_at']


class FinancialScoreCreateSerializer(serializers.Serializer):
    farm = serializers.PrimaryKeyRelatedField(queryset=Farm.objects.all())

    def validate_farm(self, value):
        user = self.context['request'].user
        if value.owner != user:
            raise serializers.ValidationError('You can only score your own farms.')
        return value
