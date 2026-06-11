from rest_framework import serializers

from farms.models import Farm
from .models import YieldForecast


class YieldForecastSerializer(serializers.ModelSerializer):
    farm_name = serializers.CharField(source='farm.farm_name', read_only=True)
    owner_email = serializers.CharField(source='farm.owner.email', read_only=True)

    class Meta:
        model = YieldForecast
        fields = [
            'id',
            'farm',
            'farm_name',
            'owner_email',
            'predicted_yield',
            'confidence_score',
            'model_used',
            'forecast_date',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'farm_name',
            'owner_email',
            'model_used',
            'predicted_yield',
            'confidence_score',
            'created_at',
            'updated_at',
        ]


class YieldForecastCreateSerializer(serializers.Serializer):
    farm = serializers.PrimaryKeyRelatedField(queryset=Farm.objects.all())
    forecast_date = serializers.DateField(required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def validate_farm(self, value):
        user = self.context['request'].user
        if value.owner != user:
            raise serializers.ValidationError('You can only generate forecasts for your own farms.')
        return value

    def validate(self, data):
        farm = data.get('farm')
        forecast_date = data.get('forecast_date')
        if forecast_date and forecast_date < farm.planting_date:
            raise serializers.ValidationError('Forecast date cannot be earlier than the farm planting date.')
        return data


class YieldForecastListSerializer(YieldForecastSerializer):
    class Meta(YieldForecastSerializer.Meta):
        fields = [
            'id',
            'farm',
            'farm_name',
            'predicted_yield',
            'confidence_score',
            'model_used',
            'forecast_date',
            'created_at',
        ]
        read_only_fields = YieldForecastSerializer.Meta.read_only_fields + ['farm']
