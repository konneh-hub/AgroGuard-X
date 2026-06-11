from rest_framework import serializers
from .models import WeatherRecord


class WeatherRecordSerializer(serializers.ModelSerializer):
    """Full serializer for weather records with nested farm information."""
    
    farm_id = serializers.IntegerField(read_only=True)
    farm_name = serializers.CharField(source='farm.farm_name', read_only=True)
    is_extreme = serializers.SerializerMethodField(read_only=True)
    weather_impact = serializers.SerializerMethodField(read_only=True)
    
    class Meta:
        model = WeatherRecord
        fields = [
            'id',
            'farm',
            'farm_id',
            'farm_name',
            'temperature',
            'humidity',
            'rainfall',
            'wind_speed',
            'weather_condition',
            'forecast_date',
            'is_extreme',
            'weather_impact',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
            'is_extreme',
            'weather_impact',
        ]
    
    def get_is_extreme(self, obj):
        """Return whether weather conditions are extreme."""
        return obj.is_extreme_weather()
    
    def get_weather_impact(self, obj):
        """Return weather impact level."""
        return obj.get_weather_impact()


class WeatherRecordCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating/updating weather records."""
    
    class Meta:
        model = WeatherRecord
        fields = [
            'farm',
            'temperature',
            'humidity',
            'rainfall',
            'wind_speed',
            'weather_condition',
            'forecast_date',
        ]
    
    def validate_humidity(self, value):
        """Validate humidity is between 0-100."""
        if not 0 <= value <= 100:
            raise serializers.ValidationError('Humidity must be between 0 and 100.')
        return value
    
    def validate_temperature(self, value):
        """Validate temperature is realistic."""
        if value < -50 or value > 60:
            raise serializers.ValidationError('Temperature must be between -50 and 60 Celsius.')
        return value
    
    def validate_wind_speed(self, value):
        """Validate wind speed is non-negative."""
        if value < 0:
            raise serializers.ValidationError('Wind speed cannot be negative.')
        return value
    
    def validate_rainfall(self, value):
        """Validate rainfall is non-negative."""
        if value < 0:
            raise serializers.ValidationError('Rainfall cannot be negative.')
        return value


class WeatherRecordListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for list endpoints."""
    
    farm_name = serializers.CharField(source='farm.farm_name', read_only=True)
    weather_impact = serializers.SerializerMethodField(read_only=True)
    
    class Meta:
        model = WeatherRecord
        fields = [
            'id',
            'farm',
            'farm_name',
            'temperature',
            'humidity',
            'weather_condition',
            'forecast_date',
            'weather_impact',
            'created_at',
        ]
        read_only_fields = [
            'id',
            'created_at',
        ]
    
    def get_weather_impact(self, obj):
        """Return weather impact level."""
        return obj.get_weather_impact()
